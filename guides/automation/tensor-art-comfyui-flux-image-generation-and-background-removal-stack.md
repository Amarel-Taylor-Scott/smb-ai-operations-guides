# Tensor.Art, ComfyUI, FLUX, Open-Weight Image Generation & Zero-Cost Background Removal Stack

Verified live on 2026-12-25. Producing consistent thumbnails, ad creatives, product cut-outs, and Ken Burns stills does not require expensive per-seat SaaS subscriptions. Combine cloud model hubs (Tensor.Art TAMS API with your own API key, Civitai, AI Horde, Hugging Face) with open-weight local/cloud engines and $0 background-removal tools.

## 1. Image generation tiers (cloud + open-weight)
- **Tensor.Art (TAMS) & Civitai ecosystems:** Ideal for specialized community LoRAs, SDXL checkpoints, and hosted ComfyUI workflows without local GPU VRAM. Note: direct unauthenticated scraping of web portals hits Cloudflare WAFs (HTTP 403); always use the official authenticated TAMS API or open endpoints like Civitai's public model catalog (`recipes/creative_civitai_public_models_api.json`), AI Horde (`recipes/creative_aihorde_active_image_models.json`), and Hugging Face Text-to-Image (`recipes/creative_hf_text_to_image_models.json`).
- **Self-hosted / reproducible node graphs:** `Comfy-Org/ComfyUI` (153k+ stars, exact JSON workflow graphs with locked seeds), `lllyasviel/stable-diffusion-webui-forge` (13k+ stars), and `black-forest-labs/flux` (26k+ stars; `FLUX.1 [schnell]` is Apache-2.0 for commercial use).
- **Full provider & price catalogs:** See `Amarel-Taylor-Scott/ai-image-generation-api-directory` (41 providers), `Amarel-Taylor-Scott/ai-image-video-models-directory`, and `Amarel-Taylor-Scott/ai-media-api-cost-index`.

## 2. $0 background removal, inpainting, upscaling & CC0 scenes
- **Background removal (cut-outs):** `danielgatis/rembg` (MIT, 26k+ stars, one-command CLI) and `ZhengPeng7/BiRefNet` (MIT, crisp hair/glass alpha mattes) replace paid Remove.bg per-image credits.
- **Inpainting & upscaling:** `Sanster/IOPaint` (Apache-2.0, object removal & outpainting) and `upscayl/upscayl` (54k+ stars, Real-ESRGAN 4x upscaling so still images stay razor-sharp under Ken Burns zooms).
- **Free CC0 / public-domain background libraries (live HTTP-200 APIs):** Poly Haven HDRIs/textures (`recipes/creative_freesound_cc0_portal.json`), Wikimedia Commons (`recipes/creative_wikimedia_commons_media_api.json`), NASA Image & Video Library (`recipes/creative_nasa_images_video_api.json`), and Internet Archive Public Domain video (`recipes/creative_internet_archive_video_api.json`).

## 3. Compile a full Image -> Cutout -> Ken Burns spec in one command
```bash
python3 tools/creative_pipeline_composer.py --op image_bg_pipeline --topic "industrial workshop blueprint" --aspect 9x16 --motion zoom_in
```
