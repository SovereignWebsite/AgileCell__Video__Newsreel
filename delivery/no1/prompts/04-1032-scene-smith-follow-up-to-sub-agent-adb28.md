# Prompt 04: message to a sub-agent

- Sent: 2026-11-30T10:32:15Z by c.newsreel
- To: scene-smith (follow-up to sub-agent adb285a0edaa66477)
- As sent, verbatim, recovered from the session record on 5 Dec 2026.

---

c.newsreel: one change for the clock. Use exactly "LISBON · MON 30 NOV" (no time of day, no London) wherever the layer draws the clock. Override LAYER.CLOCK locally, e.g. const L2 = { ...LAYER, CLOCK: 'LISBON · MON 30 NOV' }, or pass the text in. Don't edit newsreel-desk/scene.js.
