# Prompt 01: sub-agent brief

- Sent: 2026-11-30T10:31:39Z by c.newsreel
- To: scene-smith (Scene-smith: weather without London)
- As sent, verbatim, recovered from the session record on 5 Dec 2026.

---

You are a scene-smith. Build ONE WebGL scene component, quickly and well, and judge your own frames honestly.

Repository: /home/user/Site__Agent__Studio. Write ONLY inside site/productions/lab/newsreel-weather-pt/ (scene.js plus small helpers). data.js is already there and is read-only. Do not edit any other file, do not commit or push, use port 8770 (a server may already be serving site/ there; reuse it). No network, no images or video, no file over 500 KB.

**Start from** site/productions/lab/newsreel-weather/scene.js. It is the finished weather scene for the same channel; the owner, Dinis Cruz, likes its look. Copy it to newsreel-weather-pt/scene.js, import ./data.js (today's data, 30 Nov 2026), keep the imports of the presenters library and fonts pointing at ../newsreel-desk/, and change only what is listed here.

1. **Remove London completely.** Dinis: "including weather (don't mention London)". No London pad, line, chip, verdict cutaway, London clock city, or London ticker item, and no Open-Meteo credit. Make the clock "LISBON 13:00" only. Do not show the time of day if the layer needs a real time; check how newsreel-desk's layer draws the clock.
2. **New ending beat, about 18 to 24 s, replacing the London check.** A full-frame cutaway, "Warnings: the mainland and the islands". Show:
   - "Mainland Portugal: no warnings";
   - "Azores: 2 yellow warnings for rain", with the areas and times from data.ipma_warnings.active_list (central group from 30 Nov 15:00 to 1 Dec 08:00; eastern group 1 Dec 03:00 to 21:00, local time as given);
   - source line: "IPMA, read 30 Nov 07:10 UTC".
   Keep it a picture, not a text block, for example a small map inset of the Azores groups, or two yellow markers beside the mainland outline.
3. **All figures from data.js.**
   - Cover (0 to 0.5 s, held still): "Faro 18.4 °C today" plus a second line "No warnings on the mainland". Source under it: "IPMA, read 30 Nov 07:08 UTC".
   - The warnings lower third (about 3 to 8 s): "No weather warnings on the mainland" / "IPMA: 2 yellow, both in the Azores · read 30 Nov 07:10 UTC". The map's district dots stay green.
   - Highs (about 8 to 14 s): Bragança 11.5, Porto 14.7, Lisboa 16.1, Faro 18.4 °C.
   - Faro three days: 18.4, 17.7, 18.5 °C with rain chance 40, 0, 0 %.
   - Every figure shows its read time and source, as before.
4. **Ticker:** dated PrompTugal.news headlines only, none of them London stories: "29 Nov · Portugal's AI gigafactory plan and where the EU call stands", "26 Nov · Portugal's tech investment is set to enter Europe's top ten", "26 Nov · Cost holds back Portuguese firms from AI more than EU peers", "26 Nov · COCUS sells Porto-region engineering hubs to firms setting up in Portugal".
5. **Narration cues (SAY), with the times you choose.** No audio; mouth cues only.
   - "The weather, from IPMA."
   - "No warnings on the mainland today; two yellow warnings for rain in the Azores."
   - "Today's highs: Bragança eleven and a half, Porto fifteen, Lisbon sixteen, and Faro eighteen, with a forty per cent chance of rain."
   - "Faro stays near eighteen for the next two days."
   - "In the Azores, heavy rain at times, from this afternoon to tomorrow evening."

   Put the exact start and end of each SAY line in a comment near the top of scene.js, because the lead uses them to time the voice. Keep seconds at about 24.

Contract and rules are as in the original: render is a pure function of t (no Math.random, Date or fetch); landscape 1280x720 and portrait 720x1280; and the AI label line ("synthetic presenter, made by code, no real person · voice made by AI") in every frame.

**Test:** http://localhost:8770/productions/lab/?scene=newsreel-weather-pt with &t= and &portrait=1. Write a small Playwright shooter into /tmp/claude-0/-home-user/c33f0b66-f464-5fbd-98b4-9e92d266ebbd/scratchpad/wpt-frames (model it on site/productions/_build/shoot.js). Shoot t = 0, 2, 5, 9, 12, 16, 20, 23.5 in both orientations. Look at the frames and fix problems; two rounds at least. Then report what it shows by time, the SAY timings, any weaknesses, and the frame paths. Work fast: the owner wants this today.
