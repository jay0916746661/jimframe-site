#!/usr/bin/env python3
"""motion-fx：把 SunUI 風動態畫面錄成影片，疊回既有 Reel 的指定區域（配音、字幕、標題不動）。

用法：
  python3 render.py spec.json --base 原片.mp4 --out 新片.mp4
  python3 render.py spec.json --preview 預覽.jpg      # 每個 beat 中間各一張，先看再渲染

spec.json（圖片路徑相對 spec 所在資料夾）：
{
  "x": 0, "y": 420, "width": 1080, "height": 1080,   // 蓋在原片哪一塊（相機控預設中間 1080×1080）
  "accent": "#D6A048", "bg": "#1d1d20",               // 各頻道品牌色
  "beats": [
    {"type":"counter","start":0,"end":5.8,"prefix":"$","value":25,"label":"一台相機的價格","kicker":"1 8 8 8","img":"round.jpg"},
    {"type":"grid","start":5.8,"end":9.6,"n":100,"unit":"張底片","sub":"出廠前就已經裝好","img":"ad.jpg"},
    {"type":"stack","start":9.6,"end":15.0,"tags":[{"html":"扛 <b>相機</b>","at":9.7,"until":11.8}],"sub":"1888 年以前"},
    {"type":"photo","start":15.0,"end":18.0,"img":"factory.jpg","title":"全部拿走"},
    {"type":"compare","start":20,"end":25,"left":"film.jpg","right":"digital.jpg","leftLabel":"底片","rightLabel":"數位","title":"差在哪"},
    {"type":"quote","start":40,"end":45,"lines":["你按按鈕","剩下的交給我們"],"sub":"柯達 1888 年廣告","img":"ad.jpg"}
  ]
}
時間用原片秒數，跟口白對齊（先用 faster-whisper 抓時間）。beat 之間不要重疊；沒有 beat 的時段原片照常顯示。
"""
import argparse, json, shutil, subprocess, tempfile, asyncio
from pathlib import Path

HERE = Path(__file__).resolve().parent
FPS = 30


async def snap(html, times, out_dir, w, h, single=None):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": w, "height": h})
        await pg.goto(html.as_uri())
        await pg.wait_for_timeout(600)
        for i, t in enumerate(times):
            await pg.evaluate(f"render({t},{int(t * FPS)})")
            await pg.screenshot(path=str(single[i] if single else out_dir / f"f{i:05d}.png"))
        await b.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--base")
    ap.add_argument("--out")
    ap.add_argument("--preview")
    a = ap.parse_args()
    spec_path = Path(a.spec).resolve()
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    w, h = spec.get("width", 1080), spec.get("height", 1080)
    x, y = spec.get("x", 0), spec.get("y", 420)
    tpl = (HERE / "template.html").read_text(encoding="utf-8")
    html = spec_path.with_name("_motion_fx.html")
    html.write_text(tpl.replace("<script>\nconst SPEC=window.SPEC;",
                                f"<script>\nwindow.SPEC={json.dumps(spec, ensure_ascii=False)};\nconst SPEC=window.SPEC;", 1),
                    encoding="utf-8")
    beats = spec["beats"]
    if a.preview:
        ts = [(b["start"] + b["end"]) / 2 for b in beats] + [b["end"] - 0.4 for b in beats]
        tmp = Path(tempfile.mkdtemp())
        files = [tmp / f"p{i}.png" for i in range(len(ts))]
        asyncio.run(snap(html, ts, None, w, h, files))
        from PIL import Image
        n = len(beats)
        sheet = Image.new("RGB", (n * 360, 720))
        for i, f in enumerate(files):
            sheet.paste(Image.open(f).resize((360, 360)), ((i % n) * 360, (i // n) * 360))
        sheet.save(a.preview, quality=90)
        print("預覽：上排是每段中間、下排是每段結尾 →", a.preview)
        return
    t0 = max(0.0, min(b["start"] for b in beats) - 0.1)
    t1 = max(b["end"] for b in beats) + 0.3
    tmp = Path(tempfile.mkdtemp())
    times = [t0 + i / FPS for i in range(int((t1 - t0) * FPS) + 1)]
    asyncio.run(snap(html, times, tmp, w, h))
    fx = tmp / "fx.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(tmp / "f%05d.png"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", str(fx)], check=True)
    enable = "+".join(f"between(t,{max(0, b['start'] - 0.1):.3f},{b['end'] + 0.3:.3f})" for b in beats)
    # feather（可選，像素）：上下邊緣漸層淡出，蓋在有漸層背景的片上不會出現硬邊；預設 0＝跟以前一樣
    # feather_bottom（可選）：下緣另外指定，下面緊接字幕時用小一點，避免透出底下原片的照片標題
    fe = int(spec.get("feather", 0))
    fb = int(spec.get("feather_bottom", fe))
    src = "[1:v]"
    pre = ""
    if fe > 0 or fb > 0:
        top = f"Y/{fe}" if fe > 0 else "1"
        bot = f"(H-1-Y)/{fb}" if fb > 0 else "1"
        pre = (f"[1:v]format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':"
               f"a='255*min(1,min({top},{bot}))'[o];")
        src = "[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.base, "-itsoffset", f"{t0:.3f}", "-i", str(fx),
                    "-filter_complex", f"{pre}[0:v]{src}overlay={x}:{y}:enable='{enable}':eof_action=pass[v]",
                    "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "copy", a.out], check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    html.unlink(missing_ok=True)
    print("完成 →", a.out)


if __name__ == "__main__":
    main()
