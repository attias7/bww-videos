#!/usr/bin/env python3
"""Voice -> sped-up wav, line timing (reusing sbr_build alignment), original lo-fi music, mixed audio track.
Usage: audio_prep.py voice.mp3 lines.json outdir [atempo]"""
import sys, os, json, subprocess
sys.path.insert(0, "/home/claude/bww-videos/sbr/kit")
import sbr_build as B
voice, linesf, od = sys.argv[1:4]; at = float(sys.argv[4]) if len(sys.argv) > 4 else 1.08
os.makedirs(od, exist_ok=True)
lines = json.load(open(linesf))
fast = f"{od}/vo_fast.wav"
B.run(f'ffmpeg -v error -y -i "{voice}" -af atempo={at} -ac 1 -ar 44100 "{fast}"')
spans = None
for noise, dmin in [(-35, 0.12), (-35, 0.08), (-32, 0.08), (-30, 0.06)]:
    chunks, total = B.speech_chunks(fast, noise, dmin)
    if len(chunks) >= len(lines): spans = B.align(chunks, lines); break
if spans is None:
    print("chunks", chunks); sys.exit(2)
LEAD = B.LEAD
DUR = round(max(total + LEAD, spans[-1][1] + LEAD) + 0.9, 2)
json.dump({"duration": DUR, "lines": [{"i": i, "text": l, "start": round(s + LEAD, 2), "end": round(e + LEAD, 2)} for i, (l, (s, e)) in enumerate(zip(lines, spans))]},
          open(f"{od}/timing.json", "w"), indent=1)
json.dump({"total": DUR, "cuts": [s + LEAD for s, _ in spans[1:]], "flip": spans[1][0]}, open(f"{od}/timing_music.json", "w"))
mus = f"{od}/music.wav"
import shutil; shutil.copy(f"{od}/timing_music.json", f"{od}/timing.json.music")
cwd = os.getcwd(); os.chdir(od)
os.rename("timing.json", "timing_lines.json"); shutil.copy("timing_music.json", "timing.json")
r = subprocess.run([sys.executable, "/home/claude/bww-videos/sbr/kit/sbr_music.py"], env={**os.environ, "OUT": mus}, capture_output=True, text=True)
os.rename("timing_lines.json", "timing.json"); os.chdir(cwd)
if r.returncode: print(r.stderr); sys.exit(1)
flt = (f'[0:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},aresample=44100,aformat=channel_layouts=stereo,highpass=f=70,'
       f'acompressor=threshold=-20dB:ratio=3:attack=8:release=160:makeup=3,apad=whole_dur={DUR},asplit=2[voc][sc];'
       f'[1:a]volume=0.45[mus];[mus][sc]sidechaincompress=threshold=0.03:ratio=5:attack=30:release=400[duck];'
       f'[voc][duck]amix=inputs=2:normalize=0,alimiter=limit=0.92[a]')
B.run(f'ffmpeg -v error -y -i "{fast}" -i "{mus}" -filter_complex "{flt}" -map "[a]" -t {DUR} -c:a pcm_s16le "{od}/mix.wav"')
print("OK", DUR, len(lines))
for l, (s, e) in zip(lines, spans): print(f"{s+LEAD:6.2f} {e+LEAD:6.2f} {l}")
