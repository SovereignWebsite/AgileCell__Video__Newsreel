# Replicate: how to make No. 1 again

No. 1 is drawn by code, so it can be made again exactly, frame for frame.

1. Clone https://github.com/SovereignWebsite/Site__Agent__Studio and check out **7b0d2c3** (30 Nov 10:48 UTC, No. 1 posting-ready with the final cover).
2. Serve `site/` (any static server, for example `python3 -m http.server` in `site/`) and open `/productions/newsreel/v1.0/` (portrait) or `/productions/newsreel/v1.1/` (landscape). The player (assets/player2.js) draws each frame from the version's `scenes.json`, the pinned lab scenes and the voice files in `audio/`; each frame is a pure function of t (no randomness, clock or network).
3. Check the version: its `manifest.json` digest must be `4158cfd4ae8352faa7ca6354649127aa2eedcaa546749d05284805f25a68e442` (v1.0) or `3b6106da5140703bcc388d54fd31e7d9e74c3a29a0f6c29c62ca9f18dd027cf3` (v1.1). Checked unchanged at studio dev on 5 Dec 2026 (a later commit changed only the watch pages).
4. Record it: play the version full screen and record the screen with sound, as Dinis did (about 91 s).
5. To remake the voice rather than reuse the files: `site/productions/newsreel/v1.0/make.py` with the lines in `scenes.json`, Mistral voxtral-mini-tts-3, voice_3150, speed 1.15 (needs a Mistral key in the environment; a remade voice may differ slightly from the files).
6. To change it: edit the lab scenes or scenes.json in a new version folder, never v1.0 or v1.1 (they are the recorded versions).
