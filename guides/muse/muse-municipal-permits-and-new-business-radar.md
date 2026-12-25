# Muse Daily Municipal Permits and New-Business Filing Radar (10 Zero-CAPTCHA Socrata Feeds)

Verified on 2026-12-25. Combines 9 verified Tier-0 municipal Socrata building-permit APIs plus New York's active corporations/LLCs open dataset ($0 no fee, zero browser, zero CAPTCHA) so Muse bots deliver clean morning commercial lead briefs to local trades and B2B vendors.

## Ten empirically verified Tier-0 JSON endpoints (all HTTP 200 on 2026-12-25)

1. **NYC Building Permits:** `https://data.cityofnewyork.us/resource/ipu4-2q9a.json`
2. **Chicago Building Permits:** `https://data.cityofchicago.org/resource/ydr8-5enu.json`
3. **Seattle Building Permits:** `https://data.seattle.gov/resource/76t5-zqzr.json`
4. **Austin Construction Permits:** `https://data.austintexas.gov/resource/3syk-w9eu.json`
5. **San Francisco Building Permits:** `https://data.sfgov.org/resource/i98e-djp9.json`
6. **Los Angeles Building Permits:** `https://data.lacity.org/resource/pi9x-tg5x.json`
7. **Dallas Building Permits:** `https://www.dallasopendata.com/resource/e7gq-4sah.json`
8. **Kansas City Building Permits:** `https://data.kcmo.org/resource/ntw8-aacc.json`
9. **Montgomery County MD Building Permits:** `https://data.montgomerycountymd.gov/resource/m88u-pqki.json`
10. **New York State Active Business Registrations:** `https://data.ny.gov/resource/n9v6-gdp6.json` (filter by recent `initial_dos_filing_date` for newly incorporated local businesses needing insurance, signage, POS, bookkeeping, and commercial build-outs).

## Morning digest workflow for Muse bots

Filter new permits by trade keywords in `work_description` or `description` (`HVAC`, `ROOF`, `ELECTRICAL`, `PLUMBING`, `TENANT`, `COMMERCIAL`), sort by estimated project `value` or `issue_date`, and hand the owner a 1-page morning shortlist with zero lead-broker commission.
