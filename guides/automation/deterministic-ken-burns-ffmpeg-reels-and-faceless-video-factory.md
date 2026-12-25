# Deterministic Ken Burns, FFmpeg Video Factories, Programmatic Reels & Karaoke Caption Pipelines ($0)

Verified live on 2026-12-25. Pure AI text-to-video models still hallucinate text, warp logos, and cost dollars per clip. Deterministic code-driven video pipelines combine high-res stills, exact FFmpeg math, WebGL/Canvas/React rendering, and word-aligned captions to ship broadcast-clean 9:16 Shorts and 16:9 explainers at near-$0 compute cost.

## 1. Zero-jitter Ken Burns pan + zoom over still images
- Standard FFmpeg `zoompan` jitters because integer pixel rounding jumps between frames. Supersampling 4x with Lanczos before `zoompan` eliminates jitter cleanly.
- Generate a ready-to-run 9:16 or 16:9 command with `tools/creative_pipeline_composer.py`:
  ```bash
  python3 tools/creative_pipeline_composer.py --op kenburns --image hero.png --output short.mp4 --aspect 9x16 --motion zoom_in --duration 6 --fps 30
  ```
- For multi-shot frame-by-frame crop planning and easing curves, use **`Amarel-Taylor-Scott/kenburns`** (MIT, pure Python stdlib).

## 2. Our deterministic video & reel factory ecosystem (MIT on GitHub)
- **FFmpeg & editing primitives:** `Amarel-Taylor-Scott/media-primitives` (safe filtergraph escaping + atrim-before-aresample checks), `Amarel-Taylor-Scott/media-remix-pipeline` (rights-gated beat-sync & 16:9->9:16 reframing), `Amarel-Taylor-Scott/cutlist`, `smartcrop`, `effectgen`, `kinetype`, `slidesmith`, and `media-catalog-indexer`.
- **Six seeded social reel factories (JSON -> HTML -> MP4):** `algoreel`, `datareel`, `mathreel`, `physicsreel`, `quizreel`, `statreel`, plus `unit-scale-shorts-maker`, `web_animation`, `worldsmith`, and `WorkoutAutoEditor`.
- **Audio, voice & exact captions:** `Amarel-Taylor-Scott/caption-geometry-engine` (orphan-free karaoke captions), `SYSTRAN/faster-whisper` (MIT, word-level timestamps), `hexgrad/kokoro` (Apache-2.0, lightweight 82M TTS), `mifi/lossless-cut`, `remotion-dev/remotion`, `ManimCommunity/manim`, and `yt-dlp/yt-dlp`.

Machine-readable catalog of all 40 deterministic toolkits: [`data/teleion_deterministic_creative_toolkits_40.jsonl`](../../data/teleion_deterministic_creative_toolkits_40.jsonl).
