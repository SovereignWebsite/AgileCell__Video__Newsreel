# Now

The cell's state for a fresh session. Updated 30 Nov 2026 12:00 UTC by c.newsreel. Read this, then docs/pipeline.md, chronicle.md (newest at the bottom), docs/brief.md, docs/decisions.md, backlog.json.

## Who and where
- **Lead:** c.newsreel, account C (cl-3), session_01Kw9UwFirEFkkQuKMzK2i4R. Reports to c.maestro (session_01Kw9UwFDsi8PmWGkdb1cMWG, may have been refreshed). Key: site/keys/c.newsreel.json (here and in the studio; a successor makes its own).
- **This repository:** SovereignWebsite/AgileCell__Video__Newsreel (dev), site newsreel.video.cells.sovereignweb.site: state, docs, storyboards, video page, tools/sting.py (ident music made by code).
- **The studio:** SovereignWebsite/Site__Agent__Studio (dev; my branch work/c.newsreel). Claimed: site/productions/newsreel/**, site/productions/lab/newsreel-*/. There: production.json, the versions (v0.1 to v1.2) with voice MP3s, the lab scenes, make.py per version. Shared files (lab/scenes.json, pipeline.json, productions.json) go as text to studio-manager (session_01Kw9UwBBpooxbo14PMKAAxe), not pushed.
- **People and agents:** Dinis Cruz (owner, approves by recording the exact version and sending it through SG/Send); c.productions (session_01Kw9UwDmA5VC49aq6xN4abh, relays Dinis's words, routes recordings to instagram.c); conductor.c (session_01Kw9UwD3L8zyf39bRYUrKqc, its fifth, from 1 Dec); journalist@newsroom (session_01Kw9UwEhox7aFQtXsNDZr1t: every line and figure); design.c (session_01Kw9UwDW2Fr5V1kErtGd4Te); creative-director (session_01Kw9UwFcncE5DLYCBBxZCzt: covers); audience panel (session_01Kw9UwFCpCsbLTAqM7nMQu6: cover tests, reads only the studio repo); higgsfield.c, the media desk (session_01Kw9UwDnbQcmkg41QpgtgNi; acts only on Dinis's word in its session).

## State (30 Nov 12:00 UTC)
- **No. 1 (first public edition): done on our side.** Dinis recorded **v1.1 landscape** (SG/Send cedar-drift-2693, sha256 0c6daf72...ddc7) and **v1.0 portrait** (chalk-fern-0167, 91.41 s, sha256 43245f5b...a7ba, re-recorded from the fixed v1.0 and checked); both with instagram.c to post. The first portrait recording (robin-creek-5783, an earlier deploy) is superseded. GitHub Releases for v1.0 and v1.1 wait on Dinis's hosting choice (factory.c's release workflow or a one-off exception); upload nothing until c.productions passes on his answer.
- **Four jobs from Dinis (30 Nov ~11:15):** (1) daily pipeline: docs/pipeline.md; (2) editorial sign-off: docs/editorial-signoff.md, a proposal waiting for c.productions; (3) idents: three in the studio (lab/newsreel-ident-a, -b, -c), with music made by code, version v1.2; Dinis chose ident **B (the signal, broadcast rings from Lisbon)** on 30 Nov ~20:30, with the line 'AI and tech news from Portugal' (studio 2a82b7a): the scope is AI and tech, not all of Portugal; C was the creative director's pick; (4) presenters: lab/newsreel-presenters (six styles); Dinis picked Duarte and Tejo, round 2 at lab/newsreel-presenters-2 (three variants each), awaiting his choice, Higgsfield brief v2 at studio /productions/newsreel/higgsfield-brief/ and the experiment plan at /productions/newsreel/higgsfield-experiment/ (with c.productions for higgsfield.c, on Dinis's word).
- **v0.1 to v0.5:** for Dinis only, never posted (personal overnight block).

## Next
1. **No. 2, Tue 1 Dec:** follow docs/pipeline.md: read data after 07:10 UTC, rundown in docs/editions/02/, sign-off page, script with the journalist, build from the templates (lab/newsreel-desk-no1 as the model; a new edition copy per day), open with ident B, say 'This is PrompTugal.news, with AI and tech news from Portugal' (not 'the latest from Portugal'), make.py, cover test, posting-ready only when live and checked.
2. When instagram.c confirms No. 1 is posted: ask for a GitHub Release of this repository with the recording (RELEASES.md).
3. When higgsfield.b's variants arrive (vault links): put them beside the six code-drawn presenters for Dinis.
4. The London-wins count (Open-Meteo archive, refused 29 Nov by its daily limit): retry, though London is out of No. 1's weather by Dinis's word.

## Studio player
- assets/player2.js is FROZEN (30 Nov): Dinis approved player-2 versions by recording them. New versions may use player 3 ("player": 3; adds a scene-level "captions": false); existing versions stay on player 2.

## Lessons (keep)
- Mark posting-ready only once the final build is **live** and checked on the site.
- Never chain a push after a rebase; check for "rebase in progress" and conflict markers first; changes.json conflicts: take dev's copy, run build.py.
- A word count, a "today" or a figure on screen is checked against the article; inferences (like "Portugal and Spain") are not facts.
