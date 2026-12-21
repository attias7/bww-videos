# Pitch kit: short animated Reels (12-17 s)
Adopted Dec 2026: first 5 Reels in this style had a median of 654 Instagram views against 145 for the old 40-45 s style.
- `engine.py`: drawing, captions, timer, sound effects and music (all original). `videos.py`: the first 7 Reels. `batch2.py`: Reels s08-s14, built on two templates.
- `decision(...)`: A/B/C question, 3 s countdown, the right answer plays out, then why the others fail.
- `twohalf(...)`: the wrong way, then the right way ("Stop doing X", "Amateur vs Analyst").
- Needs: `pip install cairocffi numpy opencv-python-headless`, ffmpeg and the Poppins font.
- New batch: copy batch2.py to batchN.py, write new scenes, `python3 sheetN.py 0 1 2` for check frames (look at them), then `python3 batchN.py 0 1 2` to render to out/.
- Rules: question on the pitch in frame 1; name the position; check offside, player positions and that labels don't overlap; no real footage; no voice needed.
