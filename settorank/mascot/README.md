# "Rank" — SetToRank's original mascot

- `poses/*.png` transparent cut-outs (~1000 px tall): sign, point, shocked, thumbsup, thinking, wave.
- Made 2026-12-15: ElevenLabs gpt-image-2 character sheet on green (sheetB.png, 184 credits for 2 takes) → Topaz 3x upscale CGI (sheetB_3x.png, 242 credits) → `DIL=18 python3 -I cut_sheet.py sheetB_3x.png poses sign point shocked thumbsup thinking wave`.
- Use in a job with the builder's `host` element: `{"type":"host","at":LINE,"src":"../mascot/poses/point.png","x":250,"y":1890,"h":560,"pop":true}`.
  Sign pose: add `"sign":{"text":"RANK\n& RENT","color":"dark","box":[0.03,0.43,0.97,0.665],"size":80}`.
- Placement: bottom-left (x≈250) keeps him clear of Instagram's right-side buttons; centre (x=540) for sign/wave moments.
- New poses: regenerate a sheet with the same character description (see the prompt in viral01 notes) and gpt-image-2, or edit sheetB with a reference.
