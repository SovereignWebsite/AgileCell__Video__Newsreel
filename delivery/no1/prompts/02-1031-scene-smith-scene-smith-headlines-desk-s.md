# Prompt 02: sub-agent brief

- Sent: 2026-11-30T10:31:59Z by c.newsreel
- To: scene-smith (Scene-smith: headlines desk scene)
- As sent, verbatim, recovered from the session record on 5 Dec 2026.

---

You are a scene-smith. Build ONE WebGL scene component, quickly and well, and judge your own frames honestly.

Repository: /home/user/Site__Agent__Studio. Write ONLY inside site/productions/lab/newsreel-headlines/ (scene.js plus small helpers). Do not edit any other file, do not commit or push, use port 8770 (a server may already be serving site/ there; reuse it). No network, no images or video, no file over 500 KB.

**Start from** site/productions/lab/newsreel-desk/scene.js. It is the finished desk scene for this channel (the PrompTugal.news newsreel), and the owner, Dinis Cruz, likes its look. It exports the shared layer (LAYER, loadInter, makeLayer) and drives Duarte, the 'anchor' presenter, from the presenters library at ../newsreel-desk/presenters-0.1.0/. Reuse it: import the shared layer from '../newsreel-desk/scene.js', and copy whatever else you need of its studio set, camera, wipe and full-frame cutaway code into your scene.js.

**The scene: "Also this week", stories 2 to 4 of newsreel No. 1, about 27 s, setting A (the desk).**
It follows story 1 (the gigafactory), so there is no cover and no ident: it opens straight on the desk with the lower third.

Three stories, each about 9 s. In each: Duarte at the desk for about 2.5 s with the story's lower third (two tiers, with "n of 4", where story 1 was "1 of 4"), then the amber wipe to a full-frame data cutaway for about 6 s, with the source line at the bottom. Use these exact words and figures; every one of them is checked against the articles.

Story 2: lower third "Portugal's tech investment" / "26 Nov · AICEP, citing Atomico, via PrompTugal.news", "2 of 4".
- Cutaway headline: "Venture capital in Portugal".
- Two bars growing from zero, with the values landing at their tops: "2025: 320 million dollars" and "2026 (estimate): 910 million dollars".
- Line: "Expected to enter Europe's top ten".
- Small print: "An estimate, relayed by Portugal's trade agency".
- Source line: "Atomico's State of European Tech 2026, via AICEP, 24 Nov 2026; PrompTugal.news, 26 Nov".

Story 3: lower third "Cost holds firms back from AI" / "26 Nov · Eurostat, via PrompTugal.news", "3 of 4".
- Cutaway headline: "Firms that considered AI but did not adopt it, 2025: cost too high".
- Two bars: Portugal 60.4 % (amber) and EU 38.4 % (teal).
- Source line: "Eurostat (isoc_eb_ai), 2025 data; PrompTugal.news, 26 Nov".

Story 4: lower third "Engineering hubs in Gaia" / "26 Nov · AICEP, via PrompTugal.news", "4 of 4".
- Cutaway headline: "COCUS in Vila Nova de Gaia: build, operate, transfer".
- Draw the model as a picture: three steps in a row, "Build" → "Operate" → "Transfer to the customer", with a small hub icon passing from COCUS to the customer.
- Small print: "From a trade-agency profile, not an audit".
- Source line: "AICEP Portugal Global; PrompTugal.news, 26 Nov".

After story 4's cutaway, wipe back to Duarte for about 1.5 s. Use his nod, and a lower third "PrompTugal.news · the latest".

The persistent layer stays on throughout: the bug, the one-line AI label, the clock "LISBON 13:00" with Lisbon only (no London anywhere), and the ticker. The ticker carries dated headlines that are not being read at that moment: "29 Nov · Portugal's AI gigafactory plan and where the EU call stands" and "29 Nov · How an AI agent changes jobs without losing its trail". No LIVE or BREAKING.

Narration cues (SAY) for the mouth. There is no audio. Put the exact start and end of each line in a comment near the top of scene.js, because the lead uses them to time the voice:
1. "Investment: an Atomico estimate puts Portugal's venture capital at nine hundred and ten million dollars this year, up from three hundred and twenty million."
2. "That would put Portugal in Europe's top ten."
3. "But cost is holding firms back. Of Portuguese companies that considered AI and did not adopt it, sixty per cent said it cost too much, against thirty-eight per cent across the EU."
4. "And in Vila Nova de Gaia, COCUS builds engineering hubs and hands them over to firms setting up in Portugal."
5. "That was the latest from PrompTugal.news."

Give each line enough room for a calm voice at about 2.6 words per second. If 27 s is too short for that, make the scene longer (up to about 36 s) and set meta.seconds to match.

Contract (site/productions/lab/harness.js):
- `meta = { id: 'newsreel-headlines', title, beat, seconds, sources }`, with sources being the three article URLs:
  - https://promptugal.news/articles/portugal-tech-investment-top-10-atomico-estimate.html
  - https://promptugal.news/articles/cost-holds-back-portuguese-firms-from-ai.html
  - https://promptugal.news/articles/cocus-vila-nova-de-gaia-tech-hubs.html
  - plus the presenters library.
- `create({canvas, THREE, reduced}) -> { render(t,w,h), dispose() }`.
- render is a pure function of t: no Math.random, Date or fetch.
- Landscape 1280x720 and portrait 720x1280.
- Text floor 18 px at 720; source lines at least 18 px.

Test: http://localhost:8770/productions/lab/?scene=newsreel-headlines with &t= and &portrait=1. Write a small Playwright shooter in /tmp/claude-0/-home-user/c33f0b66-f464-5fbd-98b4-9e92d266ebbd/scratchpad/hl-frames, modelled on site/productions/_build/shoot.js. Shoot about 10 times across the scene, in both orientations. Look at the frames and fix problems; do at least two rounds. Then report:
- what it shows by time;
- the SAY timings and meta.seconds;
- weaknesses;
- the frame paths.

Work fast: the owner wants this today.
