# Influencers, Industry Creators, Podcasts, and Marketing Space Intelligence Radar

Verified on 2026-12-25. Every industry has public educators, podcasters, YouTube channels, newsletter publishers, and marketing practitioners who surface emerging tools, ad angles, platform changes, and workflow shifts months before textbooks or enterprise analysts notice. Muse bots track these public creator ecosystems cleanly using zero-key standard web feeds.

## Zero-key public creator & marketing discovery endpoints (verified HTTP 200)

1. **iTunes Public Podcast Search API across ANY industry (`itunes.apple.com/search?media=podcast`)**:
   - Returns structured JSON with show titles, publisher names, episode counts, genres, and **direct public RSS `feedUrl` links** for any vertical query:
     - Marketing & SMB growth: `recipes/pulse_itunes_podcasts_marketing.json`
     - AI, LLMs & Engineering: `recipes/pulse_itunes_podcasts_ai.json`
     - Blue-collar trades (HVAC, plumbing, roofing, contracting): `recipes/pulse_itunes_podcasts_trades.json`
2. **YouTube Public Channel Atom Feeds (`youtube.com/feeds/videos.xml?channel_id=...`)**:
   - Zero API key, zero CAPTCHA, instant XML of the latest 15 videos with titles, publish timestamps, and URLs for any public industry channel (`recipes/pulse_yt_huggingface_atom.json`, `recipes/pulse_yt_google_devs_atom.json`, `recipes/muse_youtube_sba_channel_atom.json`).
3. **Verified Marketing & Creator Publications (RSS/Atom, HTTP 200)**:
   - **HubSpot Marketing Blog RSS** (`recipes/pulse_hubspot_marketing_rss.json`)
   - **Social Media Examiner RSS** (`recipes/pulse_socialmediaexaminer_rss.json`)
   - **Ahrefs SEO & Marketing Blog RSS** (`recipes/pulse_ahrefs_blog_rss.json`)
   - **Copyblogger RSS** (`recipes/pulse_copyblogger_rss.json`)
   - **Hugging Face Blog RSS** (`recipes/pulse_hf_blog_rss.json`) & **Lobste.rs AI RSS** (`recipes/pulse_lobsters_ai_rss.json`)

## Fair-use, attribution, and anti-hype safeguards
- Always store factual 1-to-3 sentence summaries with exact source URL and publisher attribution (`rights_score.py` enforces fair-use compliance).
- Never copy-paste paid course material, private newsletters, or full video transcripts verbatim.
- Score every creator trend using our 18-axis `muse_realtime_scout` profile (`realtime_velocity` + `signal_corroboration` + `rights_compliance`): a viral claim from 1 influencer stays low-confidence until corroborated by primary docs, pricing pages, or measurable tests.
