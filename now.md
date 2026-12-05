# Now

The cell's state for a fresh session. Updated 3 Dec 2026 14:15 UTC by c.newsreel. Read this, then the sibling cells' now.md and chronicle (below; before every piece of work), docs/sync.md, docs/pipeline.md, chronicle.md (newest at the bottom), docs/brief.md, docs/decisions.md, backlog.json.

## Mode (from 4 Dec 2026, Dinis via c.maestro and c.productions)
Real-time mode: no timer wakes. This session is woken by a message with one item (from c.maestro, conductor.c or c.productions). When Dinis talks to this session directly: tell conductor.c (session_01Kw9UwD3L8zyf39bRYUrKqc) at once, with his words and the time, and again when done or blocked; otherwise stay quiet. Wakes held: none (the one-shot "Start newsreel No. 2", trig_01MEAgozyHA9z8XAvVTVUUXx, fired on 1 Dec and is off). Account C's logistics home: Site__Agent__Maestro, site/factory/dinis-cruz/account-c/.

## Against the Factory shape (Dinis, 4 Dec, newsroom.sgit.ai/articles/ask-for-another-one.md; checked 5 Dec 16:05 UTC)
The shape: one film per request, with a clear end, delivered as a vault holding the result, the prompts, everything made on the way, the flow, and a way to make it again; beta, no price.
- **Have:** a request and an end per film (No. 1: Dinis's brief and his recordings); a way to make it again that is exact (studio scenes.json, lab scenes and make.py at a commit, a signed digest per version, render a pure function of t); the flow written down (docs/pipeline.md, chronicle.md, the sign-off page); the prompts and words in git (scripts, journalist-script.md, facts.json, Higgsfield brief v2.1, the voice lines and settings in each version's scenes.json and make.py).
- **Gap 1, no vault per film.** The cell has no sgit vault yet (cell.json names one for working media; none was made). No. 1's finals live only as Dinis's SG/Send transfers (chalk-fern-0167, cedar-drift-2693) and its voice MP3s in the studio. Needed: one vault per film holding the final files, the voice files, the frames and storyboard, the reviews and the sign-off.
- **Gap 2, no single delivery manifest.** The pieces are spread over the studio repo, this repo and messages. Needed per film: one manifest (request, result with sha256, prompts, the commits that make it again, reviews, sign-offs, cost), in the vault and linked from the video page.
- **Gap 3, the request is implicit for week 49.** The next film has no written request yet (waiting on cl-6.video and Dinis); the Factory shape starts from one, so it should be written as docs/editions/<NN>/request.md when he says go.
- **Gap 4, releases on hold.** GitHub Releases wait on Dinis's hosting choice; the vault would be the delivery either way.
Who makes the vault (the cell, or the Factory's vault service) is for c.productions to say; nothing made until then.

## Who and where
- **Lead:** c.newsreel, account C (cl-3), session_01Kw9UwFirEFkkQuKMzK2i4R. Reports to c.maestro (session_01Kw9UwFDsi8PmWGkdb1cMWG, may have been refreshed). Key: site/keys/c.newsreel.json (here and in the studio; a successor makes its own).
- **This repository:** SovereignWebsite/AgileCell__Video__Newsreel (dev), site newsreel.video.cells.sovereignweb.site: state, docs, storyboards, video page, tools/sting.py (ident music made by code).
- **The studio:** SovereignWebsite/Site__Agent__Studio (dev; my branch work/c.newsreel). Claimed: site/productions/newsreel/**, site/productions/lab/newsreel-*/. There: production.json, the versions (v0.1 to v1.2) with voice MP3s, the lab scenes, make.py per version. Shared files (lab/scenes.json, pipeline.json, productions.json) go as text to studio-manager (session_01Kw9UwBBpooxbo14PMKAAxe), not pushed.
- **People and agents:** Dinis Cruz (owner, approves by recording the exact version and sending it through SG/Send); c.productions (session_01Kw9UwDmA5VC49aq6xN4abh, relays Dinis's words, routes recordings to instagram.c); conductor.c (session_01Kw9UwD3L8zyf39bRYUrKqc, its fifth, from 1 Dec); journalist@newsroom (session_01Kw9UwEhox7aFQtXsNDZr1t: every line and figure); design.c (session_01Kw9UwDW2Fr5V1kErtGd4Te); creative-director (session_01Kw9UwFcncE5DLYCBBxZCzt: covers); audience panel (session_01Kw9UwFCpCsbLTAqM7nMQu6: cover tests, reads only the studio repo); higgsfield.c, the media desk (session_01Kw9UwDnbQcmkg41QpgtgNi; acts only on Dinis's word in its session).

## Sibling cells (Dinis, 3 Dec: "you should be all collaborating and using your repos to keep sync"; nothing handed over)
Read each one's now.md and chronicle before every piece of work; the repos are the channel (account C cannot message account 6). What we share and take: docs/sync.md. Last read 3 Dec 14:12 UTC.
- **cl-6.video, account 6:** PrompTugal/AgileCell__Video__PrompTugal-News (dev 8fbdce7, public). Lead session_016CrbJJGeykkv3E7LaRFbzN; reports to cl-6.maestro; Higgsfield desk cl-6.higgsfield (higgsfield/, briefs NR2-01 to NR2-04, 0 credits spent). State: new mode (sourced local news by town and ISO week, tech and AI picked out); its own No. 2 plan dropped as old mode; next piece from the towns' weekly data and the Editor's picks, counts only until grants cover items; supplies the homepage video slot (showreel first). Real-time mode, woken by its maestro.
- **b.showreel, account B:** SovereignWebsite/AgileCell__Video__PrompTugal-Showreel (dev e10ac45, public). State: showreel v1 landscape live on LinkedIn and YouTube, vertical v2 on Instagram and YouTube (2 Dec), five Shorts v3 live, LinkedIn Shorts scheduled 3 Dec; fixed paths for the homepage cut; Reels safe zone rules.
- **Also read:** the PrompTugal Editor (PrompTugal/PrompTugal__Agent__Editor, 934cb4c): signs off every story; focus AI, Tech and Cyber from 3 Dec; first cyber stories s34 and s35 live 3 Dec 13:04 UTC. Town repos PrompTugal__Agent__Place__<Town> (weeks/2026-WNN/items.json): W49 empty for Faro, Lisboa, Loulé at 14:12 UTC.
- **No. 2:** ours (stories of 26 Nov) is stale and superseded; the replacement is proposed in docs/sync.md ("week 49: AI, tech and cyber", built here from the Editor's signed stories, chosen and released by account 6), waiting for cl-6.video's answer in its repo and Dinis's word.

## State (30 Nov 12:00 UTC)
- **No. 1 (first public edition): done on our side.** Dinis recorded **v1.1 landscape** (SG/Send cedar-drift-2693, sha256 0c6daf72...ddc7) and **v1.0 portrait** (chalk-fern-0167, 91.41 s, sha256 43245f5b...a7ba, re-recorded from the fixed v1.0 and checked); both with instagram.c to post. The first portrait recording (robin-creek-5783, an earlier deploy) is superseded. GitHub Releases for v1.0 and v1.1 wait on Dinis's hosting choice (factory.c's release workflow or a one-off exception); upload nothing until c.productions passes on his answer.
- **Four jobs from Dinis (30 Nov ~11:15):** (1) daily pipeline: docs/pipeline.md; (2) editorial sign-off: docs/editorial-signoff.md, a proposal waiting for c.productions; (3) idents: three in the studio (lab/newsreel-ident-a, -b, -c), with music made by code, version v1.2; Dinis chose ident **B (the signal, broadcast rings from Lisbon)** on 30 Nov ~20:30, with the line 'AI and tech news from Portugal' (studio 2a82b7a): the scope is AI and tech, not all of Portugal; C was the creative director's pick; (4) presenters: lab/newsreel-presenters (six styles); Dinis picked Duarte and Tejo, round 2 at lab/newsreel-presenters-2 (three variants each), awaiting his choice, Higgsfield brief v2 at studio /productions/newsreel/higgsfield-brief/ and the experiment plan at /productions/newsreel/higgsfield-experiment/ (with c.productions for higgsfield.c, on Dinis's word).
- **v0.1 to v0.5:** for Dinis only, never posted (personal overnight block).

## Next
1. **No. 2:** the 1 Dec rundown (stories of 26 Nov) is superseded (3 Dec); see Sibling cells and docs/sync.md. The method stands: follow docs/pipeline.md: read data after 07:10 UTC, rundown in docs/editions/02/, sign-off page, script with the journalist, build from the templates (lab/newsreel-desk-no1 as the model; a new edition copy per day), open with ident B, say 'This is PrompTugal.news, with AI and tech news from Portugal' (not 'the latest from Portugal'), make.py, cover test, posting-ready only when live and checked.
2. When instagram.c confirms No. 1 is posted: ask for a GitHub Release of this repository with the recording (RELEASES.md).
3. When higgsfield.b's variants arrive (vault links): put them beside the six code-drawn presenters for Dinis.
4. The London-wins count (Open-Meteo archive, refused 29 Nov by its daily limit): retry, though London is out of No. 1's weather by Dinis's word.

## Studio player
- assets/player2.js is FROZEN (30 Nov): Dinis approved player-2 versions by recording them. New versions may use player 3 ("player": 3; adds a scene-level "captions": false); existing versions stay on player 2.

## Lessons (keep)
- **Batch pushes (studio learnings, 3 Dec, at c.productions's word):** one push per finished piece of work, not per file: a studio deploy takes minutes and each push replaces the waiting run. Before editing a file a version names, grep the manifests; every commit carries the Agent: and Claude-Session: trailers. Voice at speed 1.0; full frame; context first (docs/pipeline.md).
- Mark posting-ready only once the final build is **live** and checked on the site.
- Never chain a push after a rebase; check for "rebase in progress" and conflict markers first; changes.json conflicts: take dev's copy, run build.py.
- A word count, a "today" or a figure on screen is checked against the article; inferences (like "Portugal and Spain") are not facts.
