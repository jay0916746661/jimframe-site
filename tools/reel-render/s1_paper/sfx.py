#!/usr/bin/env python3
"""S1 紙卡動畫音效合成器（沿用 drafts/s1-paper/reference_sfx.py 合成法）。

依 episode JSON 的 T（各句起點秒數與總長）與 scenes 類型自動排入音效：
- whoosh：場景切換圓形轉場
- thud：蓋章、大字砸下、劃掉、鼓點
- pop：紙卡掉入、膠囊彈出、紙屑
- tick：年份／數字滾動
- snare：鼓手場景反拍
- clap：脈動圓圈（掌聲／強調）

用法：
  python3 sfx.py tools/reel-render/episodes/socialdance101/b2_05_savoy-battle-1937.json --out sfx.wav
"""
from __future__ import annotations

import argparse
import json
import wave
from pathlib import Path
from typing import Any

import numpy as np

SR = 48000


def _lp(x: np.ndarray, a: float) -> np.ndarray:
    y = np.zeros_like(x)
    v = 0.0
    for k in range(len(x)):
        v += a * (x[k] - v)
        y[k] = v
    return y


def _env(n: int, att: float, dec: float) -> np.ndarray:
    t = np.arange(n) / SR
    return np.minimum(1.0, t / att) * np.exp(-np.maximum(0.0, t - att) / dec)


def whoosh(rng: np.random.Generator, d: float = 0.45) -> np.ndarray:
    n = int(d * SR)
    x = rng.standard_normal(n)
    t = np.linspace(0.0, 1.0, n)
    a = 0.02 + 0.25 * np.sin(np.pi * t) ** 2
    y = np.zeros(n)
    v1 = v2 = 0.0
    for k in range(n):
        v1 += a[k] * (x[k] - v1)
        v2 += a[k] * 0.3 * (x[k] - v2)
        y[k] = v1 - v2
    return y * (np.sin(np.pi * t) ** 1.5) * 3.0


def thud(rng: np.random.Generator) -> np.ndarray:
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (55 + 60 * np.exp(-t * 20)) * t) * _env(n, 0.003, 0.18)
    punch = _lp(rng.standard_normal(n), 0.08) * _env(n, 0.001, 0.03) * 3.0
    return body + punch


def pop() -> np.ndarray:
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f = 900 * np.exp(-t * 30) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.002, 0.04)


def tick(rng: np.random.Generator) -> np.ndarray:
    n = int(0.03 * SR)
    return rng.standard_normal(n) * _env(n, 0.0005, 0.004) * 0.8


def snare(rng: np.random.Generator) -> np.ndarray:
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n) * _env(n, 0.001, 0.05) * 0.9
    tone = np.sin(2 * np.pi * 190 * t) * _env(n, 0.001, 0.05) * 0.5
    return noise + tone


def clap(rng: np.random.Generator) -> np.ndarray:
    n = int(0.25 * SR)
    return _lp(rng.standard_normal(n), 0.5) * _env(n, 0.001, 0.06) * 2.0


def generate_sfx(episode: dict[str, Any], out_wav: Path, seed: int = 3) -> Path:
    t_info = episode["T"]
    starts: list[float] = [float(x) for x in t_info["starts"]]
    dur: float = float(t_info["duration"])
    scenes: list[dict[str, Any]] = episode["scenes"]

    total_samples = int(dur * SR)
    out = np.zeros(total_samples, dtype=np.float64)
    rng = np.random.default_rng(seed)

    def add(t_sec: float, sig: np.ndarray, gain: float) -> None:
        if t_sec < 0:
            t_sec = 0.0
        idx = int(t_sec * SR)
        if idx >= total_samples:
            return
        seg = sig[: total_samples - idx]
        out[idx : idx + len(seg)] += seg * gain

    for i, sc in enumerate(scenes):
        t0 = starts[i]
        t_end = starts[i + 1] if i + 1 < len(starts) else dur
        seg_dur = max(0.5, t_end - t0)
        stype = sc["type"]
        params = sc.get("params", {})

        if i > 0:
            add(max(0.0, t0 - 0.05), whoosh(rng), 0.5)

        if stype == "stamp_title":
            mode = params.get("mode", "slam")
            if mode == "stamp":
                add(t0 + 0.35, thud(rng), 1.2)
                if params.get("confetti", True):
                    for k in range(8):
                        add(t0 + 0.7 + k * 0.07, pop(), 0.3)
            else:
                add(t0 + 0.55, thud(rng), 1.2)

        elif stype == "number_roll":
            add(t0 + 0.12, pop(), 0.6)
            for k in range(12):
                if t0 + 0.6 + k * 0.08 < t_end:
                    add(t0 + 0.6 + k * 0.08, tick(rng), 0.5)

        elif stype == "photo_card":
            add(t0 + 0.12, pop(), 0.6)
            if "count_to" in params:
                for k in range(14):
                    if t0 + 0.2 + k * 0.1 < t_end:
                        add(t0 + 0.2 + k * 0.1, tick(rng), 0.4)

        elif stype == "vs_cards":
            add(t0 + 0.12, pop(), 0.6)
            add(t0 + 0.30, pop(), 0.6)

        elif stype == "drum_beat":
            n_beats = min(12, int((seg_dur - 0.4) / 0.5))
            for k in range(max(1, n_beats)):
                add(t0 + 0.5 + k * 0.5, thud(rng) if k % 2 == 0 else snare(rng), 0.6)

        elif stype == "crowd_dots":
            add(t0 + 0.12, pop(), 0.5)
            for k in range(10):
                if t0 + 0.3 + k * 0.12 < t_end:
                    add(t0 + 0.3 + k * 0.12, tick(rng), 0.3)

        elif stype == "strike_pulse":
            add(t0 + 0.45, thud(rng), 0.6)
            n_claps = min(10, max(3, int((seg_dur - 1.0) / 0.18)))
            for k in range(n_claps):
                t_c = t0 + 0.95 + k * 0.15 + float(rng.random()) * 0.05
                if t_c < t_end:
                    add(t_c, clap(rng), 0.35)

        elif stype == "question_cta":
            n_opts = len(params.get("options", []))
            for k in range(max(1, n_opts)):
                add(t0 + 0.6 + k * 0.3, pop(), 0.6)

        elif stype == "big_word":
            add(t0 + 0.25, pop(), 0.6)

    peak = float(np.max(np.abs(out))) if len(out) else 0.0
    if peak > 1e-6:
        out = out / peak * 0.8

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())
    return out_wav


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate S1 paper SFX wav from episode JSON.")
    ap.add_argument("episode", help="Path to episode JSON")
    ap.add_argument("--out", default="sfx.wav", help="Output wav path")
    args = ap.parse_args()
    ep = json.loads(Path(args.episode).read_text(encoding="utf-8"))
    generate_sfx(ep, Path(args.out))
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
