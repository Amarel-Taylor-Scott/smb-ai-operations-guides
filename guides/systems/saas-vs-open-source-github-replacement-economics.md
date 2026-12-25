# Real Public-Company SaaS Incumbents (Live SEC EDGAR 10-K) vs Open-Source GitHub Replacements

Verified live from official SEC EDGAR XBRL filings (`data.sec.gov`) and GitHub API on 2026-12-25. Understanding the scale and pricing model of major incumbent SaaS companies helps SMBs, startups, and enterprises decide when to buy turnkey SaaS versus self-host open-source GitHub alternatives.

| Public Company | SEC CIK | Latest Annual Revenue (10-K) | Period End / Filed | Primary Open-Source GitHub Alternatives |
|---|---|---:|---|---|
| [INTUIT INC.](https://www.sec.gov/edgar/browse/?CIK=0000896878) | `0000896878` | $21.45B | 2026-07-31 (filed 2026-09-09) | `invoiceninja/invoiceninja, akaunting/akaunting, frappe/erpnext` |
| [HubSpot, Inc.](https://www.sec.gov/edgar/browse/?CIK=0001404655) | `0001404655` | $3.13B | 2025-12-31 (filed 2026-02-11) | `twentyhq/twenty, frappe/crm, mautic/mautic, chatwoot/chatwoot` |
| [Procore Technologies, Inc.](https://www.sec.gov/edgar/browse/?CIK=0001611052) | `0001611052` | $1.32B | 2025-12-31 (filed 2026-02-24) | `frappe/erpnext, IfcOpenShell/IfcOpenShell, makeplane/plane` |
| [HOME DEPOT, INC.](https://www.sec.gov/edgar/browse/?CIK=0000354950) | `0000354950` | $164.68B | 2026-02-01 (filed 2026-03-18) | `inventree/InvenTree, frappe/erpnext` |
| [SERVICENOW, INC.](https://www.sec.gov/edgar/browse/?CIK=0001373715) | `0001373715` | $13.28B | 2025-12-31 (filed 2026-01-29) | `n8n-io/n8n, zammad/zammad, activepieces/activepieces` |
| [Cloudflare, Inc.](https://www.sec.gov/edgar/browse/?CIK=0001477333) | `0001477333` | $2.17B | 2025-12-31 (filed 2026-02-26) | `goauthentik/authentik, keycloak/keycloak, wazuh/wazuh` |
| [Salesforce, Inc.](https://www.sec.gov/edgar/browse/?CIK=0001108524) | `0001108524` | $41.52B | 2026-01-31 (filed 2026-03-02) | `twentyhq/twenty, espocrm/espocrm, chatwoot/chatwoot` |
| [Toast, Inc.](https://www.sec.gov/edgar/browse/?CIK=0001650164) | `0001650164` | $6.15B | 2025-12-31 (filed 2026-02-18) | `tastyigniter/TastyIgniter, odoo/odoo` |

## Honest Build-vs-Buy Break-Even Rules
1. **Keep turnkey SaaS when monthly seat spend is under $250/mo and you have zero dedicated IT staff:** Maintaining Linux VPS patches, PostgreSQL backups, SSL renewals, and upgrades costs 3 to 6 engineering hours/month. Never spend $800 of engineer time to save a $49/mo SaaS bill.
2. **Switch to open-source GitHub systems when per-seat or usage taxes cross $1,000/mo:** Typical inflection points are CRM >10 seats (`twentyhq/twenty`), ETL connector rows (`airbytehq/airbyte` + `duckdb/duckdb`), workflow tasks >50k/mo (`n8n-io/n8n`), SSO/MFA seat taxes (`goauthentik/authentik`), support agents >8 (`chatwoot/chatwoot`), or fleet GPS >15 trucks (`traccar/traccar` + `VROOM-Project/vroom`).
3. **Check licences before modifying:** Prefer MIT and Apache-2.0 for commercial embedding; review AGPL-3.0 (`frappe/crm`, `espocrm`, `getlago`, `plausible`) and custom dual licences carefully before bundling into a hosted resale product.

Machine-readable SEC benchmark table: [`data/public_company_sec_benchmarks.jsonl`](../../data/public_company_sec_benchmarks.jsonl).
