"""測試 Threads 關鍵字搜尋權限（只讀，不發文、不留言）。

用 coffeestory101 的 token 搜「咖啡」，看能不能拿到「別人」的公開貼文。
拿得到 → 之後可以用 API 找貼文＋回覆別人；拿不到 → 要申請 threads_keyword_search 進階權限。
"""
import sys

from poster import load_tokens, resolve_names, api, scrub

ACCOUNT = sys.argv[1] if len(sys.argv) > 1 else "coffeestory101"
QUERY = sys.argv[2] if len(sys.argv) > 2 else "咖啡"

tokens = load_tokens()
resolve_names(tokens)
tok = tokens.get(ACCOUNT)
if not tok:
    print(f"找不到 {ACCOUNT} 的 token；有的帳號：{sorted(tokens)}")
    sys.exit(1)

me = api("GET", "me", tok, fields="id,username")["username"]
print(f"帳號：{me}")

found = 0
for st in ("RECENT", "TOP"):
    try:
        data = api("GET", "keyword_search", tok, q=QUERY, search_type=st,
                   fields="id,username,timestamp,permalink,text").get("data", [])
    except RuntimeError as e:
        print(f"[{st}] 搜尋失敗：{scrub(e, tokens)}")
        continue
    others = [d for d in data if d.get("username") != me]
    found += len(others)
    print(f"[{st}] 共 {len(data)} 則，其中別人的 {len(others)} 則")
    for d in data[:8]:
        print("  ", d.get("username"), d.get("timestamp", "")[:16], (d.get("text") or "").replace("\n", " ")[:40])

print("結論：", "可以用 API 搜到別人的貼文" if found else "搜不到別人的貼文，需要申請進階權限")
