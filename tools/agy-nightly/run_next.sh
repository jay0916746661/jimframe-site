#!/usr/bin/env bash
set -euo pipefail

# 確保在 launchd 的精簡環境下也能找到 agy 與 gh
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:${PATH:-}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="${AGY_NIGHTLY_REPO_DIR:-$(cd "$SCRIPT_DIR/../.." && pwd)}"
QUEUE_FILE="${AGY_NIGHTLY_QUEUE_FILE:-$SCRIPT_DIR/queue.txt}"
DONE_FILE="${AGY_NIGHTLY_DONE_FILE:-$SCRIPT_DIR/done.txt}"
LOG_DIR="${AGY_NIGHTLY_LOG_DIR:-$HOME/Library/Logs/agy-nightly}"
MAX_OPEN_PRS="${AGY_NIGHTLY_MAX_OPEN_PRS:-2}"
TIMEOUT_DURATION="${AGY_NIGHTLY_TIMEOUT:-90m}"
AGY_MODE="${AGY_NIGHTLY_MODE:-accept-edits}"
SKIP_GIT_SYNC="${AGY_NIGHTLY_SKIP_GIT_SYNC:-0}"
CUSTOM_PROMPT="${AGY_NIGHTLY_CUSTOM_PROMPT:-}"

mkdir -p "$LOG_DIR"
TODAY="$(date '+%Y-%m-%d')"
LOG_FILE="$LOG_DIR/$TODAY.log"

log() {
  printf '[%s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" | tee -a "$LOG_FILE"
}

# 防止重疊執行
LOCK_DIR="${TMPDIR:-/tmp}/com.jimframe.agy-nightly.lock"
if ! mkdir "$LOCK_DIR" 2>/dev/null; then
  log "已有另一個 agy-nightly 正在執行（$LOCK_DIR 存在），本次略過。"
  exit 0
fi
cleanup() {
  rmdir "$LOCK_DIR" 2>/dev/null || true
}
trap cleanup EXIT

log "=== agy-nightly 開始執行 ==="
log "REPO_DIR=$REPO_DIR"
log "QUEUE_FILE=$QUEUE_FILE"
log "MAX_OPEN_PRS=$MAX_OPEN_PRS TIMEOUT=$TIMEOUT_DURATION"

# 1. 檢查必要工具
for cmd in git gh agy; do
  if ! command -v "$cmd" >/dev/null 2>&1; then
    log "錯誤：找不到指令 $cmd（PATH=$PATH）"
    exit 1
  fi
done
log "agy 版本：$(agy --version 2>&1 | tr '\n' ' ')"

cd "$REPO_DIR"

# 2. 更新 main（沿用既有的 sparse-checkout，不下載 photos/ videos/）
if [[ "$SKIP_GIT_SYNC" != "1" ]]; then
  DIRTY_FILES="$(git status --porcelain --untracked-files=no | grep -vE 'tools/agy-nightly/(queue|done)\.txt$' || true)"
  if [[ -n "$DIRTY_FILES" ]]; then
    log "工作目錄有未提交的變更，為避免覆蓋現有進度，本次停止："
    printf '%s\n' "$DIRTY_FILES" | tee -a "$LOG_FILE"
    exit 1
  fi

  CURRENT_BRANCH="$(git rev-parse --abbrev-ref HEAD)"
  if [[ "$CURRENT_BRANCH" != "main" ]]; then
    log "目前分支為 $CURRENT_BRANCH，切回 main..."
    git checkout main >>"$LOG_FILE" 2>&1
  fi

  log "執行 git pull --ff-only（維持既有 sparse-checkout）..."
  git pull --ff-only >>"$LOG_FILE" 2>&1
else
  log "AGY_NIGHTLY_SKIP_GIT_SYNC=1，略過 git checkout/pull。"
fi

# 3. 檢查目前 open PR 數量，達上限（預設 2 個）就停
OPEN_PR_COUNT="$(gh pr list --author @me --state open --json number --jq 'length')"
log "目前 open PR 數量：$OPEN_PR_COUNT（上限：$MAX_OPEN_PRS）"
if [[ "$OPEN_PR_COUNT" -ge "$MAX_OPEN_PRS" ]]; then
  log "open PR 已達 $MAX_OPEN_PRS 個以上，本次不開新任務。目前清單："
  gh pr list --author @me --state open >>"$LOG_FILE" 2>&1 || true
  log "=== agy-nightly 結束（PR 達上限） ==="
  exit 0
fi

# 4. 從 queue.txt 挑第一張 status: open 的任務卡
if [[ ! -f "$QUEUE_FILE" ]]; then
  log "找不到佇列檔：$QUEUE_FILE"
  exit 1
fi

extract_status() {
  local task_file="$1"
  awk '
    BEGIN { in_fm = 0 }
    /^---[[:space:]]*$/ {
      if (in_fm == 0) { in_fm = 1; next }
      else { exit }
    }
    in_fm == 1 && /^status:[[:space:]]*/ {
      val = $0
      sub(/^status:[[:space:]]*/, "", val)
      sub(/[[:space:]]*#.*$/, "", val)
      gsub(/^[[:space:]]+|[[:space:]]+$/, "", val)
      print val
      exit
    }
  ' "$task_file"
}

SELECTED_ID=""
SELECTED_FILE=""

while IFS= read -r raw_line || [[ -n "$raw_line" ]]; do
  line="${raw_line%%#*}"
  line="$(printf '%s' "$line" | xargs)"
  [[ -z "$line" ]] && continue

  match=""
  if [[ -f "$REPO_DIR/tasks/${line}.md" ]]; then
    match="tasks/${line}.md"
  else
    for candidate in "$REPO_DIR"/tasks/"${line}"-*.md; do
      if [[ -f "$candidate" ]]; then
        match="tasks/$(basename "$candidate")"
        break
      fi
    done
  fi

  if [[ -z "$match" ]]; then
    log "略過 $line：在 tasks/ 找不到對應的任務卡檔案。"
    continue
  fi

  card_status="$(extract_status "$REPO_DIR/$match")"
  if [[ "$card_status" != "open" ]]; then
    log "略過 $line（$match）：狀態為 '${card_status:-未標示}'（只會挑 status: open 的任務卡）。"
    continue
  fi

  SELECTED_ID="$line"
  SELECTED_FILE="$match"
  break
done < "$QUEUE_FILE"

if [[ -z "$SELECTED_ID" ]]; then
  log "佇列中沒有任何 status: open 的任務卡可執行，結束。"
  log "=== agy-nightly 結束（無待辦 open 卡） ==="
  exit 0
fi

log "選定任務卡：$SELECTED_ID（$SELECTED_FILE，status: open）"

# 5. 組合 prompt 並以 headless 模式執行 agy（禁用 --dangerously-skip-permissions）
if [[ -n "$CUSTOM_PROMPT" ]]; then
  PROMPT="$CUSTOM_PROMPT"
else
  PROMPT="Read ${SELECTED_FILE} and do it in this repository (${REPO_DIR}, do not make a new clone). Create branch agy/${SELECTED_ID} from main, implement the task, tick the acceptance checklist, fill the implementation log, set status: review in ${SELECTED_FILE}, push agy/${SELECTED_ID}, and open a PR to main with gh. End the PR description with a '## 產出' section (花多久、交了什麼、產出連結). Hard rules: NEVER merge any PR, NEVER push to main, NEVER post to real social accounts, NEVER commit .mp4/.mp3 files, NEVER touch photos/, videos/, or any queue csv files (ig_queue.csv, fb_queue.csv, queue.csv, yt_queue.csv), NEVER add or read secrets/tokens, and NEVER git add tools/agy-nightly/queue.txt or done.txt."
fi

log "開始執行 agy -p（--mode $AGY_MODE --output-format text --print-timeout $TIMEOUT_DURATION）..."
set +e
agy -p "$PROMPT" \
  --mode "$AGY_MODE" \
  --output-format text \
  --print-timeout "$TIMEOUT_DURATION" \
  < /dev/null >>"$LOG_FILE" 2>&1
AGY_EXIT=$?
set -e

log "agy 執行結束，exit code=$AGY_EXIT"

if [[ "$AGY_EXIT" -ne 0 ]]; then
  log "任務 $SELECTED_ID 執行未成功（exit=$AGY_EXIT），保留在 $QUEUE_FILE 待下次處理。"
  log "=== agy-nightly 結束（失敗） ==="
  exit "$AGY_EXIT"
fi

# 6. 執行成功：將卡號從 queue.txt 移至 done.txt
TMP_QUEUE="$(mktemp)"
awk -v target="$SELECTED_ID" '
  BEGIN { removed = 0 }
  {
    trimmed = $0
    sub(/#.*$/, "", trimmed)
    gsub(/^[[:space:]]+|[[:space:]]+$/, "", trimmed)
    if (!removed && trimmed == target) {
      removed = 1
      next
    }
    print $0
  }
' "$QUEUE_FILE" > "$TMP_QUEUE"
mv "$TMP_QUEUE" "$QUEUE_FILE"
printf '%s\t%s\t%s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$SELECTED_ID" "$SELECTED_FILE" >> "$DONE_FILE"
log "已將 $SELECTED_ID 從 queue.txt 移至 done.txt。"

log "=== agy-nightly 結束（成功） ==="
