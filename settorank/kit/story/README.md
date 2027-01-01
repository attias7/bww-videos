# SetToRank story videos (animated, faceless, agency owners)
Setup: `pip install --break-system-packages kokoro-onnx soundfile`, `mkdir -p models tmp out`, then download
kokoro-v1.0.onnx and voices-v1.0.bin into models/ from
https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/
Run from this folder: `python3 voice.py stories/X.json`, `python3 make.py sheet stories/X.json` (look at tmp/sheet.jpg),
`python3 make.py video stories/X.json` -> out/str_<slug>.mp4. About 1 minute. No paid credits, no computer needed.
stories/*.json holds the script (9 lines), trade, business, services, colours and the highlighted word per line.
story.html holds the scenes, tied to line numbers. For a different story, copy story.html, rewrite scenes, keep helpers,
and point make.py at the copy. Do not just swap the trade: every episode needs its own story.
Structure: result first -> rewind -> the action -> the payoff -> one product line + free first site.
Rules: fictional businesses only, 555 numbers, "Animated example" on screen, no earnings, payments, clients or results invented.
Only claim features shown on settorank.com. Put approved videos' log rows in settorank/episodes.csv.
