# Deterministic Web Action & Portal Lookup Recipes (XRef Locator Ladder Standard)

Verified on 2026-12-25. A plain-English technical specification for storing deterministic, repeatable browser and HTTP portal lookup recipes inside an Org Brain so AI agents execute public `.gov` and open-data checks in seconds instead of burning vision tokens guessing buttons.

## Why deterministic recipes beat blind browser guessing

When a small business AI bot checks a subcontractor's state license, verifies a trucking ELD on FMCSA, or pulls new commercial building permits from city open data, blind vision-clicking fails whenever pages scroll or load slowly. Storing a structured recipe in GitHub (`recipes/*.json`) with lightweight searchable metadata in Org Brain lets any Playwright, Puppeteer, or HTTP agent run exact steps with post-condition verification.

## The 5-Tier XRef Locator Ladder (always prefer the lowest tier available)

| Tier | Mechanism | Stability | Example |
|---|---|---|---|
| **Tier 0** | Direct public JSON or CSV endpoint (Socrata / official open data) | Highest (zero DOM breakage, zero browser cost) | `GET https://data.wa.gov/resource/m8qx-ubtq.json?$where=contractorlicensenumber='...'` |
| **Tier 1** | Semantic ARIA role + accessible label (`role=textbox[name="..."]`) | High (survives CSS framework rewrites) | `role=combobox[name="Search by"]` |
| **Tier 2** | Stable DOM `id`, `name`, or `data-testid` CSS selector | High on government ASP.NET / classic forms | `input#txtSearchBy`, `select#SelectStatus`, `table#example` |
| **Tier 3** | Label-anchored relative XPath (never absolute `/html/body/div[4]/...`) | Medium-high fallback when IDs rotate | `//table[@id='example']//tbody//tr`, `//input[@name='pht_lic']` |
| **Tier 4** | Viewport-relative anchor (diagnostic fallback only) | Lowest; triggers selector-drift alert | Recorded viewport width/height only to detect layout shifts |

## Strict safety & legal rules (enforced by automated tests)

1. **Public unauthenticated portals only:** Every recipe in `recipes/` targets public US `.gov` or official municipal open-data endpoints ($0 no fee, no login scraping).
2. **Strict anti-CAPTCHA halt policy (`captcha_policy: "halt_and_handoff_to_human"`):** Never solve, click through, or bypass CAPTCHAs, Turnstile, or anti-bot challenges. If a portal carries a CAPTCHA (such as CA CSLB or OR CCB), the recipe explicitly declares `human_checkpoint_before_submit: true` so the agent fills only the public form fields deterministically and pauses for the human operator to complete the check in a visible browser window.
3. **Post-condition verification & drift detection:** Every recipe declares `verify` assertions (HTTP 200, expected JSON keys or status values) so a weekly canary detects portal redesigns automatically.

## Live verified recipes included (`recipes/`)

- [`recipes/wa_lni_contractors_api.json`](../../recipes/wa_lni_contractors_api.json): Tier 0 WA L&I active contractors JSON API + Tier 2 UI fallback (`secure.lni.wa.gov/verify/`)
- [`recipes/tx_tdlr_license_search.json`](../../recipes/tx_tdlr_license_search.json): Tier 2/3 Texas TDLR HVAC & electrical active license search (`tdlr.texas.gov/LicenseSearch/`)
- [`recipes/fmcsa_eld_registry.json`](../../recipes/fmcsa_eld_registry.json): Tier 2/3 FMCSA registered ELD table extraction (`eld.fmcsa.dot.gov/List`, `table#example`)
- [`recipes/ca_cslb_license_prefill.json`](../../recipes/ca_cslb_license_prefill.json): Tier 2/3 CA CSLB license pre-fill with explicit human CAPTCHA checkpoint
- [`recipes/or_ccb_license_prefill.json`](../../recipes/or_ccb_license_prefill.json): Tier 2/3 OR CCB active license pre-fill with explicit human CAPTCHA checkpoint
- [`recipes/nyc_building_permits_socrata.json`](../../recipes/nyc_building_permits_socrata.json): Tier 0 NYC Open Data commercial/building permits JSON query
- [`recipes/chicago_building_permits_socrata.json`](../../recipes/chicago_building_permits_socrata.json): Tier 0 Chicago building permits JSON query
- [`recipes/seattle_building_permits_socrata.json`](../../recipes/seattle_building_permits_socrata.json): Tier 0 Seattle building permits JSON query
- [`recipes/austin_construction_permits_socrata.json`](../../recipes/austin_construction_permits_socrata.json): Tier 0 Austin construction permits JSON query
