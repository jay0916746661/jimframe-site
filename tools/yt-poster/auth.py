#!/usr/bin/env python3
"""YouTube 頻道授權小工具（在 Jim 的 Mac 上執行，一個頻道跑一次）

用法：
  pip3 install --user google-auth-oauthlib google-api-python-client
  python3 auth.py ~/Downloads/client_secret_xxx.json

會開瀏覽器 → 選帳號 → 選「要授權的品牌頻道」→ 允許。
終端機會印出頻道名稱與一把 refresh token。
把 token 貼到 GitHub：jimframe-site → Settings → Secrets → Actions
Secret 名稱用下面印出來的 YT_TOKEN_<代號>（代號對照 channels.csv）。
token 只出現在你自己的終端機，不要貼進任何對話。
"""
import sys

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube",
]


def main():
    if len(sys.argv) < 2:
        print("用法：python3 auth.py <下載的 client_secret JSON 路徑>")
        sys.exit(1)
    flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
    creds = flow.run_local_server(port=0, prompt="consent", access_type="offline")
    yt = build("youtube", "v3", credentials=creds)
    ch = yt.channels().list(part="snippet", mine=True).execute()["items"][0]
    print()
    print("授權成功的頻道：", ch["snippet"]["title"], "｜頻道 ID：", ch["id"])
    print("請到 GitHub Secrets 新增：YT_TOKEN_<這個頻道的代號>")
    print("值（refresh token）：")
    print(creds.refresh_token)


if __name__ == "__main__":
    main()
