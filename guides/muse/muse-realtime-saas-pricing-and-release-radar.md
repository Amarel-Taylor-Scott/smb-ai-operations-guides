# Muse Real-Time SaaS Pricing, Outage, and Open-Source Release Radar ($0 Feeds)

Verified on 2026-12-25. How Muse bots detect small-business software price hikes, new AI features, service outages, and open-source accounting/CRM releases in real time using free public JSON and Atom endpoints.

## Verified zero-cost real-time feeds

| Feed | Protocol & URL pattern | Update speed | What Muse extracts |
|---|---|---|---|
| Hacker News Algolia API | `https://hn.algolia.com/api/v1/search_by_date?query=...&tags=story` | Real-time (seconds) | New open-source SMB tools, SaaS pricing-hike discussions, cloud outage alerts |
| GitHub Releases Atom | `https://github.com/OWNER/REPO/releases.atom` (Invoice Ninja, Akaunting, Bigcapital, ERPNext, GnuCash) | Real-time on release | Exact version tag, breaking changes, security fixes for self-hosted SMB apps |
| YouTube Official Channel Atom | `https://www.youtube.com/feeds/videos.xml?user=sba` (or `?channel_id=...`) | Real-time on upload | Official SBA webinars, QuickBooks/Square/Jobber/Toast feature announcements |

## Emitting `newer_than` price-delta bits without losing history

1. When a Muse bot detects a pricing-change announcement on a public feed, it fetches the vendor's official pricing URL (`as_of` stamped today) and compares against `data/software_pricing.jsonl`.
2. Never delete the older verified row; publish a new dated bit connected with `newer_than` stating the old price, new price, effective date, and official pricing link.
