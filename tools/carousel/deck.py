"""收藏型輪播產生器（2026-12-02）：一份 Markdown → 一組 1080×1350 JPG，不用 Claude、不用配音、不花 ElevenLabs 點數。

為什麼是這種格式：12/1 數據裡「一張看完」型輪播的收藏＋分享率 6.7–8.6%（爵士九種節奏、台南雙年展地圖），
一般故事 Reel 只有 2–3%。工具線（輪播）帶追蹤、故事線（Reel）帶觀看。

輸入（drafts/carousel/<id>.md，Gemini 寫稿選「輪播」會直接產生這個格式）：

    ---
    channel: jazz101                 # tools/gemini-writer/channels.json 的代號
    id: jazz-nine-styles             # 檔名與佇列 id 用，英數與 -
    title: 九種爵士風格               # 封面大字（12 字內最好）
    kicker: 一張看完                  # 封面小字（可省略）
    cta: 收藏起來，下次聽爵士對照看     # 最後一張（可省略）
    publish_at: 2026-12-05 12:00      # 有填才會排進 IG 佇列（--queue）
    ---
    ## New Orleans Jazz｜1910s        # 一個 ## 一個項目：名稱｜標籤（標籤可省略）
    一句話重點（第一行會放大）
    其餘說明，一到三行就好。

    ## Swing｜1930s
    ...

    ```caption
    IG 文案全文（含 hashtag）
    ```

輸出：social/media/<頻道資料夾>/<id>_1.jpg …（封面 → 一張看完總表 → 每項一張 → 結尾）
用法：
    python3 tools/carousel/deck.py drafts/carousel/jazz-nine-styles.md            # 只出圖
    python3 tools/carousel/deck.py drafts/carousel/jazz-nine-styles.md --queue    # 出圖＋加一列 IG 待發
    python3 tools/carousel/deck.py --sample                                       # 用內建範例試跑
"""
import argparse
import csv
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
W, H = 1080, 1350
M = 96  # 左右邊界

# 每個頻道一組顏色：底、字、強調、淡字。帳號與素材資料夾跟佇列一致。
STYLE = {
    "jazz101":       dict(bg="#14161c", fg="#f3ede2", accent="#e0a43b", sub="#9a9488", account="jazz101tw", folder="jazz101"),
    "art101":        dict(bg="#f1ebe0", fg="#1f1d1a", accent="#2f5d50", sub="#7a7266", account="art101.tw", folder="art101"),
    "coffee101":     dict(bg="#f3ece2", fg="#2a1d14", accent="#9b5a2c", sub="#8a7a6a", account="coffeestory101", folder="coffee101"),
    "guitar101":     dict(bg="#181512", fg="#efe6d8", accent="#c8553d", sub="#9c9284", account="theguitarstory101", folder="guitar101"),
    "sd101":         dict(bg="#1b1426", fg="#f4eef8", accent="#e06c9f", sub="#a59bb3", account="socialdance101", folder="sd101"),
    "perfume101":    dict(bg="#f4eeea", fg="#2b2226", accent="#a2546b", sub="#8c7f84", account="perfume101tw", folder="perfume101"),
    "drink":         dict(bg="#16130f", fg="#f2e8d6", accent="#c79a4a", sub="#9a8f7c", account="drinkstory.tw", folder="drink"),
    "untold":        dict(bg="#eef1f3", fg="#1b2329", accent="#d1495b", sub="#6f7b84", account="untold.trip0", folder="untold"),
    "reading":       dict(bg="#f5f1e8", fg="#22201b", accent="#3d5a80", sub="#857f72", account="reading.after", folder="reading"),
    "philosophy101": dict(bg="#e9e6df", fg="#1d1c1a", accent="#7b2d26", sub="#7d786f", account="philosophy101.tw", folder="philosophy101"),
    "psychology101": dict(bg="#e9e6df", fg="#1d1c1a", accent="#7b2d26", sub="#7d786f", account="philosophy101.tw", folder="philosophy101"),
    "weekendmap":    dict(bg="#f2efe6", fg="#1f2a24", accent="#2e7d5b", sub="#77806f", account="taipei.weekendmap", folder="weekendmap"),
    "mountainsea":   dict(bg="#eaf0ee", fg="#17262a", accent="#2b6f8a", sub="#6c7d80", account="taiwan.mountainsea", folder="mountainsea"),
    "jimframe":      dict(bg="#111111", fg="#f2f2f2", accent="#d9b26f", sub="#9a9a9a", account="jimframe", folder="jimframe"),
    "rent":          dict(bg="#18362c", fg="#f4eee2", accent="#f0a43a", sub="#a9b8b0", account="untold.rent", folder="untold.rent"),
    "bubbletea":     dict(bg="#4a2e1f", fg="#f6ead6", accent="#f0b35a", sub="#c2a98f", account="bubbletea.origins", folder="bubbletea.origins"),
    "brand":         dict(bg="#0f1b2d", fg="#f2ead8", accent="#c9a45c", sub="#8d93a0", account="brand.origins.tw", folder="brand.origins.tw"),
    "camerakong":    dict(bg="#161616", fg="#efe9df", accent="#d6a23a", sub="#8f8a80", account="camerakong.tw", folder="camerakong"),
    "dessert":       dict(bg="#fbf8f3", fg="#2a2420", accent="#c2185b", sub="#8a817a", account="dessert.origins", folder="dessert"),
    "flower":        dict(bg="#e9e8e6", fg="#22211f", accent="#7a5c8f", sub="#85827e", account="flower.origins", folder="flower"),
    "zhinv":         dict(bg="#fff4f4", fg="#2b1f22", accent="#e0566f", sub="#8f7f82", account="zhinv.diary", folder="zhinv"),
}
DEFAULT = dict(bg="#f3f0ea", fg="#1e1e1e", accent="#b4532a", sub="#808080", account="", folder="misc")

FONT_DIRS = ["/usr/share/fonts/opentype/noto", "/usr/share/fonts/noto-cjk", "/usr/share/fonts/truetype/noto"]


def font(weight, size):
    names = {"bold": ["NotoSansCJK-Bold.ttc", "NotoSansCJKtc-Bold.otf"],
             "regular": ["NotoSansCJK-Regular.ttc", "NotoSansCJKtc-Regular.otf", "NotoSansCJK-Medium.ttc"]}[weight]
    for d in FONT_DIRS:
        for n in names:
            p = Path(d) / n
            if p.exists():
                # .ttc 第 3 個是 TC（繁中）：0 JP、1 KR、2 SC、3 TC
                return ImageFont.truetype(str(p), size, index=3 if p.suffix == ".ttc" else 0)
    sys.exit("找不到 Noto Sans CJK 字型：sudo apt-get install -y fonts-noto-cjk")


EMOJI = re.compile("[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f]")


def wrap(draw, text, f, width):
    """中英混排斷行：中文逐字、英文以單字為單位；行首不放標點；最後一行不留單獨一兩個字。字型沒有 emoji，一律拿掉。"""
    text = EMOJI.sub("", text).strip()
    tokens = re.findall(r"[A-Za-z0-9'’\-\.]+|\s+|.", text)
    lines, cur = [], ""
    for t in tokens:
        trial = cur + t
        if draw.textlength(trial, font=f) <= width or not cur:
            cur = trial
        else:
            if t in "，。、；：！？）」』,.!?;:)" and cur:
                cur += t
                continue
            lines.append(cur.rstrip())
            cur = t.lstrip()
    if cur.strip():
        lines.append(cur.rstrip())
    if len(lines) >= 2 and len(lines[-1]) <= 2 and len(lines[-2]) > 4:
        lines[-1] = lines[-2][-2:] + lines[-1]
        lines[-2] = lines[-2][:-2]
    return lines


def parse(md_text):
    # Gemini 草稿前面會有註解與提醒行，設定區塊不一定在第一行
    m = re.search(r"^---\n(.*?)\n---\n(.*)$", md_text.strip() + "\n", re.S | re.M)
    if not m:
        sys.exit("檔案開頭要有 --- 包起來的設定（channel、id、title）")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("#")[0].strip() if k.strip() != "publish_at" else v.strip()
    body = m.group(2)
    cap = re.search(r"```caption\n(.*?)```", body, re.S)
    meta["caption"] = cap.group(1).strip() if cap else ""
    body = re.sub(r"```caption\n.*?```", "", body, flags=re.S)
    items = []
    for block in re.split(r"^## ", body, flags=re.M)[1:]:
        head, _, rest = block.partition("\n")
        if head.strip().startswith(("出處", "待查", "Google 搜尋")):
            continue
        name, _, tag = head.partition("｜")
        lines = [l.strip() for l in rest.strip().splitlines() if l.strip()]
        items.append({"name": name.strip(), "tag": tag.strip(), "lead": lines[0] if lines else "", "body": lines[1:]})
    for k in ("channel", "id", "title"):
        if not meta.get(k):
            sys.exit(f"設定少了 {k}")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", meta["id"]):
        sys.exit("id 只能用小寫英數與 -")
    if not 2 <= len(items) <= 12:
        sys.exit(f"項目要 2–12 個（現在 {len(items)} 個）")
    return meta, items


def canvas(s):
    im = Image.new("RGB", (W, H), s["bg"])
    return im, ImageDraw.Draw(im)


def footer(d, s, page, total):
    f = font("regular", 26)
    d.text((M, H - 92), "@" + s["account"] if s["account"] else "", font=f, fill=s["sub"])
    t = f"{page}／{total}"
    d.text((W - M - d.textlength(t, font=f), H - 92), t, font=f, fill=s["sub"])


def cover(meta, items, s, total):
    im, d = canvas(s)
    d.rectangle([M, 300, M + 120, 312], fill=s["accent"])
    if meta.get("kicker"):
        d.text((M, 340), meta["kicker"], font=font("bold", 48), fill=s["accent"])
    y = 430
    for line in wrap(d, meta["title"], font("bold", 120), W - 2 * M):  # noqa
        d.text((M, y), line, font=font("bold", 120), fill=s["fg"])
        y += 150
    names = "・".join(i["name"] for i in items[:6]) + ("…" if len(items) > 6 else "")
    for line in wrap(d, names, font("regular", 36), W - 2 * M)[:3]:
        d.text((M, y + 30), line, font=font("regular", 36), fill=s["sub"])
        y += 52
    d.text((M, H - 200), "往左滑 →", font=font("bold", 40), fill=s["fg"])
    footer(d, s, 1, total)
    return im


def overview(meta, items, s, total):
    im, d = canvas(s)
    d.text((M, 110), meta.get("kicker") or "一張看完", font=font("bold", 40), fill=s["accent"])
    d.text((M, 165), meta["title"], font=font("bold", 64), fill=s["fg"])
    n = len(items)
    top, bottom = 300, H - 140
    row = (bottom - top) / n
    fn, ft, fl = font("bold", min(46, int(row * 0.36))), font("regular", min(30, int(row * 0.26))), font("regular", min(30, int(row * 0.26)))
    for i, it in enumerate(items):
        y = top + i * row
        d.line([(M, y), (W - M, y)], fill=s["sub"], width=1)
        d.text((M, y + row * 0.14), f"{i + 1:02d}", font=ft, fill=s["accent"])
        x = M + 80
        d.text((x, y + row * 0.10), it["name"], font=fn, fill=s["fg"])
        if it["tag"]:
            tw = d.textlength(it["tag"], font=ft)
            d.text((W - M - tw, y + row * 0.16), it["tag"], font=ft, fill=s["sub"])
        lead = wrap(d, it["lead"], fl, W - M - x)[0] if it["lead"] else ""
        d.text((x, y + row * 0.52), lead, font=fl, fill=s["sub"])
    d.text((M, H - 92), "存起來，對照著用", font=font("regular", 26), fill=s["sub"])
    t = f"2／{total}"
    d.text((W - M - d.textlength(t, font=font("regular", 26)), H - 92), t, font=font("regular", 26), fill=s["sub"])
    return im


def detail(i, it, n, s, page, total):
    im, d = canvas(s)
    fN, fT, fL, fB = font("bold", 96), font("regular", 40), font("bold", 50), font("regular", 38)
    name = wrap(d, it["name"], fN, W - 2 * M)
    lead = wrap(d, it["lead"], fL, W - 2 * M)
    body = [wrap(d, para, fB, W - 2 * M) for para in it["body"]]
    h = len(name) * 120 + (84 if it["tag"] else 0) + 40 + 68 + len(lead) * 72 + 24 + sum(len(b) * 58 + 18 for b in body)
    y = max(240, min(int((H - h) / 2) - 40, 420))
    d.text((M, 120), f"{i + 1:02d} / {n:02d}", font=font("bold", 36), fill=s["accent"])
    for line in name:
        d.text((M, y), line, font=fN, fill=s["fg"])
        y += 120
    if it["tag"]:
        d.text((M, y + 14), it["tag"], font=fT, fill=s["sub"])
        y += 84
    y += 40
    d.rectangle([M, y, M + 80, y + 8], fill=s["accent"])
    y += 68
    for line in lead:
        d.text((M, y), line, font=fL, fill=s["fg"])
        y += 72
    y += 24
    for b in body:
        for line in b:
            if y > H - 180:
                break
            d.text((M, y), line, font=fB, fill=s["fg"])
            y += 58
        y += 18
    footer(d, s, page, total)
    return im


def ending(meta, s, total):
    im, d = canvas(s)
    cta = meta.get("cta") or "收藏起來，需要的時候再翻"
    y = 480
    for line in wrap(d, cta, font("bold", 72), W - 2 * M):
        d.text((M, y), line, font=font("bold", 72), fill=s["fg"])
        y += 100
    if s["account"]:
        d.text((M, y + 40), f"追蹤 @{s['account']}", font=font("regular", 44), fill=s["accent"])
    footer(d, s, total, total)
    return im


def render(md_path, out_dir=None):
    meta, items = parse(Path(md_path).read_text(encoding="utf-8"))
    s = {**DEFAULT, **STYLE.get(meta["channel"], {})}
    out = Path(out_dir) if out_dir else ROOT / "social/media" / s["folder"]
    out.mkdir(parents=True, exist_ok=True)
    total = len(items) + 3
    pages = [cover(meta, items, s, total), overview(meta, items, s, total)]
    pages += [detail(i, it, len(items), s, i + 3, total) for i, it in enumerate(items)]
    pages.append(ending(meta, s, total))
    files = []
    for k, im in enumerate(pages, 1):
        p = out / f"{meta['id']}_{k}.jpg"
        im.save(p, quality=90, optimize=True)
        files.append(p)
    print(f"出圖 {len(files)} 張 → {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    return meta, s, files


def queue(meta, s, files):
    """在 IG 佇列加一列待發（id 重複就不加）。CSV 一律 QUOTE_ALL。"""
    if not meta.get("publish_at"):
        print("沒填 publish_at，不排佇列")
        return
    p = ROOT / "tools/meta-poster/ig_queue.csv"
    with p.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    fields = list(rows[0].keys())
    qid = f"{meta['id']}-c"
    if any(r["id"] == qid for r in rows):
        print(f"佇列已有 {qid}，不重複加")
        return
    row = {k: "" for k in fields}
    row.update({"id": qid, "account": s["account"], "publish_at": meta["publish_at"], "type": "carousel",
                "media": " ".join(str(f.relative_to(ROOT)) for f in files),
                "caption": meta.get("caption") or meta["title"], "status": "待發"})
    rows.append(row)
    with p.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)
    print(f"已排進 IG 佇列：{qid} {s['account']} {meta['publish_at']}")


SAMPLE = """---
channel: jazz101
id: sample-deck
title: 三種爵士節奏
kicker: 一張看完
cta: 收藏起來，下次聽爵士對照看
---
## Swing｜1930s
八分音符一長一短，像在走路
大樂團時代的舞廳節奏，貝斯一拍一下往前走。

## Bossa Nova｜1950s 末
吉他輕輕撥，像在講悄悄話
巴西音樂加上 Cool Jazz 的和聲。

## Jazz Fusion｜1970s
插上電，跟搖滾混在一起
電吉他、合成器和放克節奏。
"""


def main():
    a = argparse.ArgumentParser()
    a.add_argument("md", nargs="?")
    a.add_argument("--queue", action="store_true", help="出圖後加一列 IG 待發（要有 publish_at）")
    a.add_argument("--out", help="輸出資料夾（預設 social/media/<頻道>/）")
    a.add_argument("--sample", action="store_true")
    o = a.parse_args()
    if o.sample:
        tmp = Path("/tmp/carousel_sample.md")
        tmp.write_text(SAMPLE, encoding="utf-8")
        render(tmp, o.out or "/tmp/carousel_sample")
        return
    if not o.md:
        a.error("要給 Markdown 檔，或用 --sample")
    meta, s, files = render(o.md, o.out)
    if o.queue:
        queue(meta, s, files)


if __name__ == "__main__":
    main()
