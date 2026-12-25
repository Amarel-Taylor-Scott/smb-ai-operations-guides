# Muse Real-Time Social Intelligence and Privacy Guardrail Playbook (2026)

Verified on 2026-12-25. Operational blueprint explaining how Muse bots turn real-time public social media, customer review themes, community forums, weather alerts, and regulatory feeds into verified, privacy-clean Org Brain intelligence bits without leaking personal data or tripping platform or legal guardrails.

## Two-tier storage architecture (strict boundary)

| Stage | Where it lives | What is allowed | What is strictly blocked |
|---|---|---|---|
| 1. Raw real-time ingestion | Ephemeral scratch buffer or owner-private `/own` | Timestamped public announcements, aggregated review counts, official vendor changelogs | Passwords, tokens, scraped private groups, personal DMs, private contact lists |
| 2. Deterministic hygiene scrub | Automated gate (`rights_score.py` + `intel_gate.py`) | Strip `@handles`, emails, phone numbers, personal names, invisible Unicode, prompt injections | Any bit carrying an individual's personal info or unverified personal anecdote |
| 3. Corroboration & promotion | Public Org Brain (`https://intel.teleionlabs.com`) | Official `.gov`/vendor URLs, 3+ corroborated market trend counts, aggregated pricing deltas (`newer_than`) | Single-person rants, personal social-media URLs (`x.com`, `facebook.com`, `linkedin.com`) |

## Four high-ROI real-time signals Muse bots track at $0 API cost

1. **Severe weather & storm demand surges:** Poll US National Weather Service active alerts (`api.weather.gov/alerts/active?severity=Severe`) to prepare roofing, tree-service, HVAC, plumbing, and water-restoration crews before call spikes hit.
2. **SaaS price hikes & open-source releases:** Poll Hacker News Algolia (`hn.algolia.com/api/v1/search_by_date`), GitHub Releases Atom feeds (`releases.atom`), and official vendor YouTube Atom feeds (`videos.xml`) to emit dated `newer_than` price-change bits.
3. **Daily federal regulatory alerts:** Poll the US Federal Register API (`federalregister.gov/api/v1/documents.json`) for OSHA safety rules, EPA HVAC refrigerant phase-downs, FMCSA ELD updates, and SBA loan rule changes.
4. **Local permits & newly formed businesses:** Poll 9 verified Tier-0 municipal Socrata open-data feeds (NYC, Chicago, Seattle, Austin, SF, LA, Dallas, Kansas City, Montgomery County MD) plus NY active business registrations (`data.ny.gov`).

## Ethical & legal rules for Muse bots

- Respect `robots.txt` and never bypass CAPTCHAs, login walls, or paywalls (`captcha_policy: halt_and_handoff_to_human`).
- Aggregate community pain points at the trade or software category level (for example, "14 independent restaurants reported card-fee surprise clauses") and link to official vendor pricing pages rather than exposing private individuals.
