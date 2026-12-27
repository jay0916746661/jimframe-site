# 免費配樂（2026-12-27 起，六弦101 先用）
Jim 指示：吉他頻道的配樂用免費生成音樂，不要一直用同一批不太搭的配樂。
- 工具：ACE-Step 1.5（MIT 授權，官方寫明生成的音樂可商用）。在 GitHub Actions 的 CPU 上跑，公開 repo 免費；一首 60 秒約 7–10 分鐘，可同時跑多首。
- 用法：Actions → `bgm-gen` → 選風格（`presets.json`）、秒數、種子。成品在該次執行的 Artifacts，留 14 天。
- 挑風格：看故事的年代和那把琴，不要每集同一首。五零年代 Les Paul＝p90_swing；Telecaster／鄉村＝tele_twang；七零年代＝seventies_rock；木吉他＝acoustic_finger；慢板、惋惜的故事＝slow_blues；六零年代 Fender＝surf_reverb。
- 指令不寫任何歌手、歌名，也不要求像某首歌。
- 驗收：沒有人聲、沒有爆音、有收尾；最後由 Jim 用耳朵決定。
- 混音：`mix.py`，人聲約 -15.5 LUFS，旁白時音樂壓低約 10 dB，停頓時拉回來；曲子太長就拿掉整數小節，讓最後一個和弦落在片尾。
