# Zero-Key Live News Search, Trend Hook APIs & Deterministic 5W1H Ideation Matrices ($0)

Verified live HTTP 200 on 2026-12-25. Great content, competitive intelligence, and timely outreach start from fresh real-world signals, not recycled prompts. This stack pairs 23 verified HTTP-200 zero-key news, trend, media, and model feeds with deterministic 5W1H x Perspective-Prism ideation.

## 1. Query live news & generate a 30-angle ideation matrix in two commands
```bash
python3 tools/creative_pipeline_composer.py --op news_search --query "open source video" --limit 5
python3 tools/creative_pipeline_composer.py --op ideate --topic "HVAC preventive maintenance"
```

## 2. Open-source news aggregation, change monitoring & ideation engines
- **Teleion MIT toolkits:** `Amarel-Taylor-Scott/feedbrief` (pure-stdlib RSS/Atom story ranker), `Amarel-Taylor-Scott/polymodal-5w1h-ideation-graph-engine` (12-mode chunking + 10-way perspective prism + recursive 5W1H ideation graph), `github-radar`, `grant-and-funding-radar`, `kaggle-radar`, and `youtube-notes`.
- **Self-hosted news & web-change infrastructure:** `DIYgod/RSSHub` (47k+ stars), `RSS-Bridge/rss-bridge`, `FreshRSS/FreshRSS`, `dgtlmoon/changedetection.io` (36k+ stars, competitor pricing/grant page diff alerts), `unclecode/crawl4ai` (89k+ stars), and `n8n-io/n8n` (215k+ stars).

## 3. All 23 empirically verified HTTP-200 creative, news, media & trend feeds

| Live Verified Zero-Key Feed / API | Category | Recipe File | Home |
|---|---|---|---|
| Hacker News Algolia Real-Time Tech & Startup News Search API | `news_search` | `recipes/creative_hn_algolia_news_search.json` | https://hn.algolia.com/api |
| Google News Topic & Keyword Search RSS Feed | `news_search` | `recipes/creative_google_news_rss_search.json` | https://news.google.com/ |
| BBC World News Official RSS Feed | `news_search` | `recipes/creative_bbc_world_news_rss.json` | https://www.bbc.com/news |
| NPR Top Stories Official RSS Feed | `news_search` | `recipes/creative_npr_news_rss.json` | https://www.npr.org/ |
| TechCrunch Startups & AI News RSS Feed | `news_search` | `recipes/creative_techcrunch_news_rss.json` | https://techcrunch.com/ |
| Ars Technica Technology News RSS Feed | `news_search` | `recipes/creative_arstechnica_news_rss.json` | https://arstechnica.com/ |
| The Verge Tech & Media RSS Feed | `news_search` | `recipes/creative_theverge_news_rss.json` | https://www.theverge.com/ |
| Wikimedia REST Top Trending Articles & Daily Pageviews API | `ideation_trends` | `recipes/creative_wikimedia_trending_pageviews.json` | https://wikitech.wikimedia.org/wiki/Analytics/AQS/Pageviews |
| Wikipedia On This Day Historical Hooks API (Daily Video Ideas) | `ideation_trends` | `recipes/creative_wikipedia_on_this_day.json` | https://api.wikimedia.org/wiki/Feed_API |
| AI Horde Decentralized Free Open-Weight Image Models API | `image_generation` | `recipes/creative_aihorde_active_image_models.json` | https://aihorde.net/ |
| Civitai Public Open-Weight Diffusion Checkpoints & LoRA API | `image_generation` | `recipes/creative_civitai_public_models_api.json` | https://civitai.com/ |
| Wikimedia Commons Free Stock Photos, Diagrams & Video Search API | `background_media` | `recipes/creative_wikimedia_commons_media_api.json` | https://commons.wikimedia.org/ |
| Poly Haven Public CC0 3D Textures, HDRIs & Models API | `background_media` | `recipes/creative_freesound_cc0_portal.json` | https://polyhaven.com/ |
| Internet Archive Public Domain B-Roll Video & Audio Search API | `background_media` | `recipes/creative_internet_archive_video_api.json` | https://archive.org/details/movies |
| Mastodon Public Hashtag RSS Feed (Decentralized Social Pulse) | `social_intel` | `recipes/creative_mastodon_public_tag_rss.json` | https://mastodon.social/ |
| NASA Public Domain Image & Video B-Roll Library API | `background_media` | `recipes/creative_nasa_images_video_api.json` | https://images.nasa.gov/ |
| Hugging Face Top Open-Weight Text-to-Image Models API (FLUX/SDXL/LoRA) | `image_generation` | `recipes/creative_hf_text_to_image_models.json` | https://huggingface.co/models?pipeline_tag=text-to-image |
| Hugging Face Top Open-Weight Text-to-Video Models API (Wan/LTX/CogVideo) | `video_generation` | `recipes/creative_hf_text_to_video_models.json` | https://huggingface.co/models?pipeline_tag=text-to-video |
| Hugging Face Top Open-Weight Background Removal & Segmentation Models API | `background_removal` | `recipes/creative_hf_image_segmentation_bg.json` | https://huggingface.co/models?pipeline_tag=image-segmentation |
| The Guardian World & Technology Open RSS Feed | `news_search` | `recipes/creative_guardian_world_rss.json` | https://www.theguardian.com/ |
| PBS NewsHour Headlines Official RSS Feed | `news_search` | `recipes/creative_pbs_newshour_rss.json` | https://www.pbs.org/newshour/ |
| CNBC Top Business & Finance News RSS Feed | `news_search` | `recipes/creative_cnbc_business_rss.json` | https://www.cnbc.com/ |
| Lobste.rs Engineering & Open-Source News RSS Feed | `news_search` | `recipes/creative_lobsters_tech_rss.json` | https://lobste.rs/ |

Machine-readable tables: [`data/creative_news_media_apis_23.jsonl`](../../data/creative_news_media_apis_23.jsonl) and [`data/oss_creative_video_social_news_24.jsonl`](../../data/oss_creative_video_social_news_24.jsonl).
