"""照片卡輪播（2026-12-03，Jim 定版）：品牌的身世＝博物館夜（深藍＋金），酒精的故事＝棉紙＋墨色。

輸入一份 JSON：
{
  "channel": "brand" | "drink",
  "id": "bo-nintendo",
  "file_no": "B01",                     # 頁尾編號
  "tag": "任天堂",                       # 右上小字
  "slides": [
    {"type":"cover","photo":"path.jpg","credit":"作者・授權・Wikimedia Commons",
     "kicker":"任天堂的身世","title":"Nintendo 先賣了<br>70 年紙牌","sub":"一句副標"},
    {"type":"chapter","photo":"可省略","credit":"…","chapter":"第 1 章｜起家","year":"1889",
     "body":"兩三行內文"},
    {"type":"end","title":"結尾一句","question":"留言問題"}
  ]
}
用法：python3 tools/carousel/photo_card.py spec.json [輸出資料夾] [--queue]
（spec 可加 "publish_at" 與 "caption"；--queue 會用 deck.py 的 queue 排進 IG 佇列；封面可不放照片）
輸出：<輸出資料夾>/<id>_01.jpg …（1080×1350）
"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright

THEME = {
    "brand": dict(name="品牌的身世", seal="身世", bg="#13233a", fg="#f3ead8", acc="#c9a45c", mut="#8d97a8", line="#2c3e58", card="#f6f1e6",
                  account="brand.origins.tw", folder="brand.origins.tw"),
    "drink": dict(name="酒精的故事", seal="酒", bg="#f3efe6", fg="#1e1c19", acc="#2f5d4f", mut="#867f73", line="#d8d0c2", card="#ffffff",
                  account="drinkstory.tw", folder="drinkstory.tw"),
}
SERIF = '"Noto Serif CJK TC","Noto Serif TC",serif'
SANS = '"Noto Sans CJK TC","Noto Sans TC",sans-serif'


def head(t, tag):
    return (f"<div style='position:absolute;left:96px;right:96px;top:70px;display:flex;align-items:center;gap:18px;"
            f"border-bottom:2px solid {t['line']};padding-bottom:22px'>"
            f"<div style='width:62px;height:62px;border-radius:50%;border:3px solid {t['acc']};color:{t['acc']};"
            f"font:900 22px {SERIF};display:flex;align-items:center;justify-content:center'>{t['seal']}</div>"
            f"<div style='font:900 36px {SERIF};color:{t['fg']}'>{t['name']}</div>"
            f"<div style='margin-left:auto;font:400 26px {SANS};color:{t['mut']}'>{tag}</div></div>")


def card(t, photo, credit, h, top=215):
    return (f"<div style='position:absolute;left:140px;top:{top}px;width:800px;background:{t['card']};padding:22px 22px 14px;"
            f"transform:rotate(-1.4deg);box-shadow:0 18px 40px rgba(0,0,0,.28)'>"
            f"<div style='height:{h}px;background:url(file://{pathlib.Path(photo).resolve()}) center/cover'></div>"
            f"<div style='font:400 18px {SANS};color:#666;margin-top:10px'>{credit}</div></div>")


def foot(t, file_no, n, total):
    return (f"<div style='position:absolute;left:96px;right:96px;bottom:60px;border-top:2px solid {t['line']};padding-top:16px;"
            f"display:flex;justify-content:space-between;font:400 22px {SANS};color:{t['mut']}'>"
            f"<span>FILE NO. {file_no}</span><span>{n:02d} / {total:02d}</span></div>")


def html(t, spec, s, n, total):
    body = head(t, spec.get("tag", ""))
    if s["type"] == "cover":
        top = 830
        if s.get("photo"):
            body += card(t, s["photo"], s.get("credit", ""), 470)
        else:
            top = 380
        body += (f"<div style='position:absolute;left:96px;right:96px;top:{top}px'>"
                 f"<div style='font:700 26px {SANS};color:{t['acc']};letter-spacing:4px'>{s.get('kicker','')}</div>"
                 f"<div style='font:900 72px/1.25 {SERIF};color:{t['fg']};margin-top:14px'>{s['title']}</div>"
                 f"<div style='font:400 34px/1.5 {SERIF};color:{t['fg']};opacity:.85;margin-top:18px'>{s.get('sub','')}</div></div>")
    elif s["type"] == "chapter":
        top = 780 if s.get("photo") else 430
        if s.get("photo"):
            body += card(t, s["photo"], s.get("credit", ""), 430)
        yr = (f"<span style='border:3px solid {t['acc']};color:{t['acc']};border-radius:30px;padding:2px 18px'>{s['year']}</span>"
               if s.get("year") else "")
        size = 38 if s.get("photo") else 54
        body += (f"<div style='position:absolute;left:96px;right:96px;top:{top}px'>"
                 f"<div style='display:flex;align-items:center;gap:14px;font:700 28px {SANS};color:{t['fg']}'>{s.get('chapter','')}{yr}</div>"
                 f"<div style='border-top:2px dashed {t['line']};margin:24px 0'></div>"
                 f"<div style='font:400 {size}px/1.65 {SERIF};color:{t['fg']}'>{s['body']}</div></div>")
    else:
        body += (f"<div style='position:absolute;left:96px;right:96px;top:360px'>"
                 f"<div style='width:120px;height:10px;background:{t['acc']}'></div>"
                 f"<div style='font:900 64px/1.35 {SERIF};color:{t['fg']};margin-top:40px'>{s['title']}</div>"
                 f"<div style='font:400 38px/1.6 {SERIF};color:{t['acc']};margin-top:48px'>{s.get('question','')}</div>"
                 f"<div style='font:400 28px {SANS};color:{t['mut']};margin-top:60px'>@{t['account']}</div></div>")
    body += foot(t, spec.get("file_no", ""), n, total)
    return (f"<html><body style='margin:0;width:1080px;height:1350px;background:{t['bg']};position:relative;overflow:hidden'>"
            f"{body}</body></html>")


async def render(spec_path, out_dir=None, queue_it=False):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    t = THEME[spec["channel"]]
    root = pathlib.Path(__file__).resolve().parents[2]
    out = pathlib.Path(out_dir) if out_dir else root / "social/media" / t["folder"]
    out.mkdir(parents=True, exist_ok=True)
    files = []
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        total = len(spec["slides"])
        for n, s in enumerate(spec["slides"], 1):
            h = out / f".tmp_{spec['id']}_{n}.html"
            h.write_text(html(t, spec, s, n, total), encoding="utf-8")
            await pg.goto(f"file://{h}")
            await pg.wait_for_timeout(250)
            f = out / f"{spec['id']}_{n:02d}.jpg"
            await pg.screenshot(path=str(f), type="jpeg", quality=90)
            h.unlink()
            files.append(f)
        await b.close()
    print(f"出圖 {len(files)} 張 → {out}")
    if queue_it:
        import importlib.util
        sp = importlib.util.spec_from_file_location("deck", pathlib.Path(__file__).with_name("deck.py"))
        deck = importlib.util.module_from_spec(sp); sp.loader.exec_module(deck)
        deck.queue({"id": spec["id"], "publish_at": spec.get("publish_at"), "caption": spec.get("caption"),
                    "title": spec["slides"][0].get("title", "")}, {"account": t["account"]}, files)
    return files


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--queue"]
    asyncio.run(render(args[0], args[1] if len(args) > 1 else None, "--queue" in sys.argv))
