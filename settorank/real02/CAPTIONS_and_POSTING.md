# real02: three new real-footage Reels (all recorded from settorank.com)

Same method as real01 (frame-by-frame phone recordings, word captions, Matt voice, original music), three different formats from the research:

| Reel | Format (research) | Length | File |
|---|---|---|---|
| scroll01 | satisfying / "watch this" visual + comment keyword | 19 s, loops | out/scroll01_basement_builds_as_you_scroll.mp4 |
| spot01 | "Can you tell which?" test (Script 11, Spot the AI site) | 24 s | out/spot01_which_page_was_ai.mp4 |
| designs01 | pick-a-number / comment bait + live product | 16 s | out/designs01_same_city_8_websites.mp4 |

## scroll01: "Watch this website when you scroll"
The real scroll-basement showcase: bare basement -> framed -> insulated -> closed in -> floors -> ready to live in, tap Free Estimate, then it
rewinds to the bare basement so the end flows back into the start (rewatches).

Caption:
This website finishes a basement while you scroll 👀
Homeowners watch the whole remodel before they ever call. Then they tap "Free Estimate".
Want one for your niche? Comment SCROLL and I'll send you the link.
#contractor #webdesign #rankandrent #basementremodel #localseo #websitedesign #smallbusiness #remodeling

Before posting:
- [ ] Reply/DM everyone who comments SCROLL (a ManyChat-style auto DM is ideal) with your link.

## spot01: "One was written by AI. Which one?"
A vs B split screen. B = the real Sparks city page (Census numbers, City of Sparks permit office, real price ranges).
A = a GENERIC page I wrote to illustrate a typical template page ("Sparks Kitchen Pros", not a real business; file real02/pageA.html).
Twist: both were AI. The difference is local data.

Caption:
Trick question. Both were AI.
Google doesn't care if AI wrote it. It cares whether the page says anything true about the town.
Comment A or B, be honest 👇
#rankandrent #seo #ai #localseo #webdesign #googleseo #contentmarketing #sidehustle

Before posting:
- [ ] Confirm SetToRank pages are AI-written with researched data (the twist depends on it).
- [ ] Page A is an illustration, not someone's real site. Keep it that way; don't swap in a real competitor.

## designs01: "Same business. Same city. 8 websites."
Grid of 8 live showcase designs (photo, noir, elegant, vista, haven, editorial, bold, premium), each one scrolls full screen with its number,
back to the grid: "All eight came out of the same tool. Comment your number."

Caption:
Same business. Same city. 8 websites. Which one gets the call? 1-8 👇
All 8 came out of the same tool. The winner gets built for a new city.
#webdesign #websitedesign #contractor #rankandrent #smallbusiness #localbusiness #uiux #design

Before posting:
- [ ] You promised to build the winner for a new city. Do it as the follow-up Reel.

## Cost
Voices: scroll01 177, designs01 134, spot01 181 ElevenLabs credits. Everything else is free (recorded from the live site).

## Rebuild
cd settorank/real02
node ../realkit/record.js scroll01_shots.json clips   # likewise spot01_shots.json, designs01_shots.json
python3 ../realkit/reel.py scroll01.json               # likewise spot01.json, designs01.json
