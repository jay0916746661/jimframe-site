#!/usr/bin/env python3
"""YouTube 頻道授權小工具（在 Jim 的 Mac 上執行）

一次授權全部頻道（建議）：
  python3 auth.py client_secret_xxx.json --all
只授權某幾個：
  python3 auth.py client_secret_xxx.json camerakong dessert

流程：每個頻道會開一次瀏覽器 → 選 jay0916746661 → 選終端機提示的那個頻道
→「進階」→「前往 JimYouTubePoster」→ 允許。
程式會核對頻道對不對，選錯會要你重來。

金鑰去哪：
- Mac 有裝 gh（GitHub CLI）且已登入 → 自動存進 GitHub Secrets（YT_TOKEN_<代號>），
  也會順便把 client JSON 存成 YT_CLIENT_JSON。
- 沒有 gh → 寫進同資料夾的 yt_tokens.txt，照檔案內容手動貼到 GitHub Secrets，貼完刪掉這個檔。
金鑰只留在你自己的電腦與 GitHub，不要貼進任何對話。
"""
import csv
import io
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

REPO = "jay0916746661/jimframe-site"
CHANNELS_URL = f"https://raw.githubusercontent.com/{REPO}/main/tools/yt-poster/channels.csv"
SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]


def load_channels():
    local = Path(__file__).with_name("channels.csv")
    text = local.read_text(encoding="utf-8") if local.exists() else \
        urllib.request.urlopen(CHANNELS_URL).read().decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def save_secret(name, value, use_gh, out):
    if use_gh:
        r = subprocess.run(["gh", "secret", "set", name, "-R", REPO, "--body", value],
                           capture_output=True, text=True)
        if r.returncode == 0:
            print(f"  ✅ 已存進 GitHub Secrets：{name}")
            return
        print(f"  ⚠️ gh 存失敗（{r.stderr.strip()[:80]}），改寫進 yt_tokens.txt")
    with out.open("a", encoding="utf-8") as fh:
        fh.write(f"{name}\n{value}\n\n")
    print(f"  📝 已寫進 {out.name}：{name}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    secret_file, wanted = args[0], args[1:]
    chans = load_channels()
    if "--all" not in sys.argv:
        chans = [c for c in chans if c["代號"] in wanted]
    if not chans:
        print("沒有要授權的頻道。代號請看 channels.csv")
        sys.exit(1)

    use_gh = shutil.which("gh") is not None and \
        subprocess.run(["gh", "auth", "status"], capture_output=True).returncode == 0
    out = Path(secret_file).resolve().with_name("yt_tokens.txt")
    print("金鑰存放：", "GitHub Secrets（gh）" if use_gh else f"{out}")
    save_secret("YT_CLIENT_JSON", Path(secret_file).read_text(encoding="utf-8"), use_gh, out)

    done, skipped = [], []
    for c in chans:
        key, name, cid = c["代號"], c["名稱"], c["頻道ID"]
        while True:
            print(f"\n=== {name}（{c['帳號代碼']}）===")
            ans = input("按 Enter 開瀏覽器授權，輸入 s 跳過：").strip().lower()
            if ans == "s":
                skipped.append(name)
                break
            flow = InstalledAppFlow.from_client_secrets_file(secret_file, SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent select_account",
                                          access_type="offline", open_browser=True)
            yt = build("youtube", "v3", credentials=creds)
            me = yt.channels().list(part="snippet", mine=True).execute()["items"][0]
            got_id, got_title = me["id"], me["snippet"]["title"]
            if (cid and got_id != cid) or (not cid and got_title != name):
                print(f"  ❌ 你選到的是「{got_title}」，不是「{name}」，再來一次")
                continue
            save_secret(f"YT_TOKEN_{key.upper()}", creds.refresh_token, use_gh, out)
            done.append(name)
            break

    print("\n完成：", "、".join(done) or "無")
    if skipped:
        print("跳過：", "、".join(skipped))
    if not use_gh and out.exists():
        print(f"\n請把 {out} 裡的每一組（名稱＋值）貼到：")
        print(f"https://github.com/{REPO}/settings/secrets/actions")
        print("貼完記得刪掉 yt_tokens.txt")


if __name__ == "__main__":
    main()
