#!/bin/bash
# 推一個檔案到 main，不用完整 clone。
#
# 為什麼需要這個：這個 repo 的 .git 有 12 GB，容器磁碟只有幾 GB。
# 用淺層 clone（--depth=1 --filter=blob:none）雖然只有 1 MB，但 git write-tree
# 會為了算整棵樹去懶載入所有檔案內容——實測跑了 17 分 55 秒、吃掉 10 GB。
# 解法是只重建改動路徑上的那幾層樹：ls-tree 讀出來，mktree --missing 由下往上
# 重建，commit-tree 接上去。--missing 是關鍵，沒有它會因為本地沒有檔案內容而失敗。
# 同一個推送：18 分鐘 → 2.4 秒。
#
# 準備（每個容器做一次）：
#   mkdir -p ~/jf && cd ~/jf && git init -q
#   git remote add origin https://github.com/jay0916746661/jimframe-site.git
#
# 用法：
#   ./push-one-file.sh tools/meta-poster/ig_queue.csv /tmp/新的.csv /tmp/commit訊息.txt
#
# 注意：每次都會重抓 main，所以多個對話同時改佇列不會互相蓋掉，
# 但你產生新檔案前一定要用 gh api 抓最新版，不要用舊的。
set -e
cd "$(dirname "$0")"
P="$1"; LOCAL="$2"; MSGF="$3"
[ -z "$P" ] || [ -z "$LOCAL" ] || [ -z "$MSGF" ] && { echo "用法: $0 <repo內路徑> <本機檔案> <commit訊息檔>"; exit 1; }
git fetch -q --depth=1 --filter=blob:none origin main
BASE=$(git rev-parse FETCH_HEAD)
BLOB=$(git hash-object -w "$LOCAL")
IFS='/' read -ra PARTS <<< "$P"
N=${#PARTS[@]}
TREES=("$(git rev-parse "$BASE^{tree}")")
for ((i=0;i<N-1;i++)); do
  T=$(git ls-tree "${TREES[$i]}" "${PARTS[$i]}" | awk '{print $3}')
  [ -z "$T" ] && { echo "找不到目錄 ${PARTS[$i]}"; exit 1; }
  TREES+=("$T")
done
CUR="$BLOB"; MODE="100644"; TYPE="blob"; NAME="${PARTS[$N-1]}"
for ((i=N-1;i>=0;i--)); do
  CUR=$( { git ls-tree "${TREES[$i]}" | grep -v -F "	$NAME" || true
           printf '%s %s %s\t%s\n' "$MODE" "$TYPE" "$CUR" "$NAME"; } | git mktree --missing )
  MODE="040000"; TYPE="tree"
  [ $i -gt 0 ] && NAME="${PARTS[$i-1]}"
done
NEWCOMMIT=$(git commit-tree "$CUR" -p "$BASE" -F "$MSGF")
git push -q origin "$NEWCOMMIT":main
echo "推送成功 $(git rev-parse --short "$NEWCOMMIT")"
git diff-tree -r --name-status "$BASE" "$CUR"
