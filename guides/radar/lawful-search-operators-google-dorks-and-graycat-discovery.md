# Lawful Search Operators, Google/Web Dorks & Creative "Gray-Cat" Public Discovery Playbook

Verified on 2026-12-25. Ordinary keyword searches drown in SEO affiliate listicles and paid ads. Combining precision search operators (`""`, `site:`, `filetype:`, `inurl:`, `intitle:`, `-site:`, `OR`), GitHub Code Search (`language:`, `path:`, `filename:`, `pushed:>`), Wayback CDX wildcards, Socrata SoQL (`$where`, `$group`), and CKAN `fq=` cuts straight to primary `.gov` PDFs, contractor registries, municipal RFPs, raw CSVs, vendor changelogs, and `llms.txt` indexes.

## Strict white-hat / lawful discovery boundary
- **YES (High-Value Lawful Discovery):** Public government documents (`site:.gov filetype:pdf`), public open-data CSVs, public SaaS pricing/changelogs/OpenAPI specs, public GitHub code/JSONL/n8n workflows, historical Wayback snapshots, and **authorized self-domain defensive audits** (`site:{YOUR_OWN_DOMAIN}` ONLY on domains you own!).
- **NEVER:** Never hunt for leaked passwords, credit cards, private customer PII, vulnerable login panels, or unauthorized server access, and never automate bots past Google CAPTCHAs (use clickable human-browser links for Google/DDG/Mojeek, or run directly against zero-CAPTCHA APIs like GitHub, Wayback CDX, Socrata, CKAN, OpenAlex, and arXiv).

## High-ROI operator cheat sheet (all 64 recipes in `data/lawful_search_operators_and_dorks_64.jsonl`)
- **Skip affiliate clutter on SaaS pricing:** `inurl:pricing "Jobber" ("per month" OR "annual") -site:g2.com -site:capterra.com`
- **Find city trade bids & RFPs:** `site:.gov filetype:pdf ("RFP" OR "IFB") "HVAC" "Texas"`
- **Find public county septic/well ordinances:** `site:.gov filetype:pdf ("septic" OR "onsite wastewater") "inspection" "{COUNTY}"`
- **Find downloadable contractor CSVs:** `site:.gov (filetype:csv OR filetype:xlsx) "licensed contractors" "{STATE}"`
- **Discover AI-ready documentation indexes:** `inurl:llms.txt "{TOPIC}"`
- **Find real runnable n8n JSON workflows:** `path:*.json "n8n-nodes-base" "invoice"` (GitHub Code Search)
- **Check historical SaaS price hikes:** `https://web.archive.org/cdx/search/cdx?url=vendor.com/pricing*&output=json&filter=statuscode:200&collapse=timestamp:6`
- **Authorized self-audit of YOUR OWN site:** `site:yourdomain.com intitle:"index of"` and `site:yourdomain.com (filetype:csv OR filetype:pdf)`

Run live parameterized query packs via [`tools/dork_and_operator_workbench.py`](../../tools/dork_and_operator_workbench.py) or generate custom packs with **Grok Bot Template #29**.
