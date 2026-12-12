#!/usr/bin/env python3
"""scripts.json＋subs.py → tools/reel-render/episodes/trial-styles/<id>.json（給 render_styles.py）"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from subs import SUBS

REPO = HERE.parents[1]
OUT = REPO / "tools/reel-render/episodes/trial-styles"; OUT.mkdir(parents=True, exist_ok=True)
S = json.loads((HERE / "scripts.json").read_text(encoding="utf-8"))
IMG = json.loads((HERE / "images.json").read_text(encoding="utf-8")) if (HERE / "images.json").exists() else {}

CH = {
 "jazz":   {"brand": "爵士101 JAZZ 101", "handle": "jazz101tw", "motif": "record", "inks": ["#FF48B0", "#0078BF"], "music": "swing"},
 "art":    {"brand": "藝術101 ART 101", "handle": "art101.tw", "motif": "frame", "inks": ["#F15060", "#00838A"], "music": "ballad"},
 "coffee": {"brand": "咖啡101 COFFEE 101", "handle": "coffeestory101", "motif": "cup", "inks": ["#B5452E", "#1F4D3A", "#E0A526"], "music": "bossa"},
 "photo":  {"brand": "拍照這件事", "handle": "", "motif": "camera", "inks": ["#FF6C2F", "#3255A4"], "music": "swing"},
}
TAG = {"A在地清單": "台北．本月", "C猜題": "猜猜看", "D清單": "一次搞懂", "D實用": "實用", "E英文": "ENGLISH"}

for eid, s in S.items():
    ch = CH[s["ch"]]; lang = "en" if s["type"] == "E英文" else "zh"
    subs = SUBS[eid]; assert len(subs) == len(s["lines"]), eid
    lines = []
    for k, (ln, sb) in enumerate(zip(s["lines"], subs)):
        lines.append({"zh": ln, "en": sb} if lang == "zh" else {"en": ln, "zh": sb})
    ep = {"id": f"trial_{eid}_{s['style'].lower()}", "style": s["style"], "lang": lang, "title": s["title"],
          "brand": ch["brand"], "handle": ch["handle"], "motif": ch["motif"], "tag": TAG.get(s["type"], ""),
          "numbered": s["type"] in ("A在地清單", "D清單", "D實用"),
          "tts": {"engine": "elevenlabs"}, "lines": lines}
    if s["style"] == "S7":
        ep["palette"] = {"inks": ch["inks"]}; ep["music"] = {"kind": ch["music"]}
    if s["type"] == "C猜題":
        ep["question"] = s["lines"][0]
    if eid in IMG:
        ep["images"] = IMG[eid]["images"]
        for k, key in enumerate(IMG[eid].get("per_line", [])):
            if key: ep["lines"][k]["img"] = key
    (OUT / f"{ep['id']}.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1), encoding="utf-8")
print("寫了", len(S), "集 →", OUT)
