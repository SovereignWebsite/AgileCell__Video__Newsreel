# Models and tools

- **Voice:** Mistral voxtral-mini-tts-3, an invented voice (voice_3150), speed 1.15, called by accounts/c/update/mistral_tts.py in the studio (the key from the environment, never written down). Every voice line is labelled on screen: "synthetic presenter, voice made by AI". From the next edition the voice runs at speed 1.0 (studio rule, 3 Dec).
- **Picture:** no generative model. Every frame is drawn by code: three.js 0.187.0 (assets/vendor), the PrompTugal.news presenters library 0.1.0 (Apache-2.0), the studio's player 2 (assets/player2.js, frozen), Inter for type.
- **Agents:** Claude agents (c.newsreel, two scene-smith sub-agents, journalist@newsroom, the creative director, the audience panel) wrote, built and checked it. No model output appears in the film except the voice.
- **Not used:** Higgsfield, generated music, any stock footage.
