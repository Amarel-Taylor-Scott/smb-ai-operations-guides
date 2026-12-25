# Searching Real Companies, Startups, Nonprofits & Lenders via Zero-Key Public Registry APIs

Verified live HTTP 200 on 2026-12-25. Agents, analysts, B2B sales teams, and Muse bots do not need $15,000/year proprietary data brokers to verify real companies, parent entities, public financials, nonprofit budgets, active banks, or newly launched startups. Six official public registries expose structured JSON with zero API key and zero CAPTCHA.

## Six verified zero-key company & entity APIs

1. **SEC EDGAR Company Tickers & CIK Map (`recipes/entity_sec_edgar_company_tickers.json`):** Maps every US public issuer ticker to its exact 10-digit CIK and legal entity name (`https://www.sec.gov/files/company_tickers.json`). Always send a descriptive `User-Agent` header per SEC fair-access policy.
2. **SEC EDGAR Live XBRL Financial Facts (`recipes/entity_sec_edgar_xbrl_companyfacts.json`):** Pulls audited historical 10-K and 10-Q US-GAAP revenues, operating income, cash, and share counts directly from `https://data.sec.gov/api/xbrl/companyfacts/CIK{10-digit}.json`.
3. **GLEIF Global Legal Entity Identifier (LEI) Registry (`recipes/entity_gleif_lei_global_registry.json`):** Searches official legal entities, headquarters addresses, registration status, and ultimate parent trees across 200+ jurisdictions via `https://api.gleif.org/api/v1/lei-records`.
4. **ProPublica Nonprofit Explorer IRS Form 990 API (`recipes/entity_propublica_nonprofit_990_api.json`):** Searches US `501(c)(3)` and other tax-exempt organizations by name or state, returning EINs, revenues, assets, and public 990 filing years.
5. **FDIC BankFind Institutions API (`recipes/entity_fdic_active_banks_api.json`):** Lists active US banks, headquarters, charter classes, and asset sizes (`https://banks.data.fdic.gov/api/institutions`) for SMB lender and SBA-bank benchmarking.
6. **Hacker News Launch HN Real Startup Feed (`recipes/entity_hn_launch_startups_api.json`):** Queries newly launched YC and independent startups in real time via Algolia JSON (`hn.algolia.com/api/v1/search_by_date?query="Launch+HN"`).

Run live queries across these registries in one command using [`tools/entity_and_repo_scout.py`](../../tools/entity_and_repo_scout.py) and summarize cleanly with **Grok Bot Template #26**.
