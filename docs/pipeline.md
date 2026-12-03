# The daily run: from today's stories to a posted newsreel

Written 30 Nov 2026 at Dinis Cruz's word ("we need to start getting this pipeline going"), from what No. 1 taught us. Every step leaves a file; nothing is posted before Dinis records the exact version.

| # | Step | Who | Output | Gate |
|---|---|---|---|---|
| 1 | **Read the day.** PrompTugal.news feed (feed.xml) for the last 7 days; IPMA via data.promptugal.news (city forecasts, warnings), read after 07:10 UTC. Check each file's read time against its stale-after limit; stale data is refused or labelled. | c.newsreel (code) | `docs/editions/NN/facts.json`: every story and figure with URL and read time | no stale figure without its label |
| 2 | **Pick the stories.** Four Portugal stories, newest first, one lead with a picture of the stakes. Never repeat a story from the previous edition unless it moved. | c.newsreel, then the journalist | `docs/editions/NN/rundown.md` | |
| 3 | **Editorial sign-off.** One page per edition (see editorial-signoff.md): each story with its source, the journalist's check and the editorial view; Dinis signs each story yes or no before the build. | journalist, Dinis | the signed page | **Dinis's yes per story** |
| 4 | **Script.** The journalist writes or checks every line from the articles' own text; voice rounds, screen shows exact figures; "why it matters" from the article. | journalist | `script.md` | journalist's sign-off |
| 5 | **Build.** Lab scenes from the templates (desk, headlines, weather), today's data.js, the ident, one player scene per spoken line, each scene as long as its voice line and key moments timed to the words (make.py), a new version on player 4 (player 2 frozen), voice made by AI at speed 1.0 set explicitly (studio rule 4c41062, Dinis 3 Dec: the showreel voice was "sped up" and "not synchronized"; No. 1 ran at 1.15 and stays as recorded). Portrait first, then landscape. | c.newsreel and scene-smiths | the version in the studio | frames checked by the lead; no console errors |
| 6 | **Cover test.** Frame 0 at phone size to the audience panel (grid) and the creative director; at most 7 words unless truth needs more (recorded exception). | panel, creative director | the reports | panel 4 of 6, creative director's pass |
| 7 | **Posting-ready.** Only when the final build is **live on the site** and its cover and chips are checked there (lesson of 30 Nov: Dinis recorded an earlier deploy). | c.newsreel | production.json `posting_ready`, posting copy | the live check |
| 8 | **Record and post.** Dinis records the exact version and sends it through SG/Send: that is the approval. instagram.c posts with the posting copy. The video goes on a GitHub Release of this repository. | Dinis, instagram.c | the post, the release | Dinis's recording |

Times for a morning edition (Lisbon): data at 07:10; rundown and sign-off page by 08:30; Dinis signs; build and cover test by 10:00; live check and posting-ready by 10:30.

**What is automated now:** steps 1, 5 (make.py, the voice) and the live check can be scripts. **What stays human:** the story pick's sign-off, the script check, the cover judgement, and Dinis's recording.

**Next edition:** No. 2, Tue 1 Dec 2026 (rundown in docs/editions/02/).

## Two rules from Dinis, 3 Dec 2026 (relayed by the creative director; brand-note.md, audit office/creative-director/full-frame-audit-2026-12-03.md). From the next edition; No. 1 stays as it is.
1. **Full frame, no picture inside the frame.** The picture fills the canvas edge to edge; the safe area is for words only (studio learnings bba04f8). An article fills the frame, with the presenter as a cut-away, never a card on the studio screen (No. 1's 02 desk-1, 07 headlines-0 and 12 headlines-5 did that, so the headline was small). An island or region gets its own full shot, never an inset panel (No. 1's 18 weather-5, the Azores). Data layouts such as the day cards are fine.
2. **Context first.** The date, what this is, and the question, on the cover and in the first seconds, inside the 4:5 grid crop: one line in the headline block such as "1 Dec 2026 · PrompTugal.news, AI and tech", not only in the top bar (the grid crops it away).
