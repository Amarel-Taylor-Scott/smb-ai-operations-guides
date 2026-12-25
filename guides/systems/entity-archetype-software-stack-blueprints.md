# Entity-Archetype Software & AI Agent Stack Blueprints (8 Company Types from Solo LLC to Scaling SaaS)

Verified on 2026-12-25. The right open-source GitHub stack depends completely on entity type, headcount, regulatory boundary, and internal engineering bandwidth. A 3-truck plumbing LLC should NOT self-host Kubernetes just to save $38/mo on accounting, whereas a 60-person B2B SaaS or 20-truck distributor can easily save $3,000 to $30,000/month by replacing per-seat SaaS taxes.

## Solo / Micro Blue-Collar Trade Shop (1-5 staff, LLC / Sole Prop) ($100k - $750k)
- **Core Open-Source GitHub Stack:** `invoiceninja/invoiceninja`, `calcom/cal.diy`, `paperless-ngx/paperless-ngx`, `n8n-io/n8n`
- **Paired Grok Bot Templates:** `grok-bot-01`, `grok-bot-02`, `grok-bot-03`, `grok-bot-05`, `grok-bot-08`
- **Estimated Infra / Ops Band:** $0 - $75/mo (vs $400-$900/mo SaaS bundle)
- **Primary Operational Win:** Zero missed calls, 60-sec truck quotes, automated receipt OCR and invoice follow-up

## Growing Multi-Truck / Multi-Location SMB (6-50 staff, S-Corp / LLC) ($750k - $10M)
- **Core Open-Source GitHub Stack:** `frappe/erpnext`, `chatwoot/chatwoot`, `traccar/traccar`, `VROOM-Project/vroom`, `documenso/documenso`, `metabase/metabase`
- **Paired Grok Bot Templates:** `grok-bot-04`, `grok-bot-06`, `grok-bot-09`, `grok-bot-16`, `grok-bot-24`
- **Estimated Infra / Ops Band:** $150 - $600/mo VPS/managed (vs $2,000-$6,500/mo per-truck SaaS)
- **Primary Operational Win:** GPS + VRP route clustering, bilingual crew dispatch, COI/e-sign automation, job-cost P&L BI

## Early-Stage Startup (2-15 staff, Delaware C-Corp) ($0 - $1M ARR)
- **Core Open-Source GitHub Stack:** `PostHog/posthog`, `makeplane/plane`, `calcom/cal.diy`, `getlago/lago`, `knadh/listmonk`, `n8n-io/n8n`, `outline/outline`
- **Paired Grok Bot Templates:** `grok-bot-18`, `grok-bot-19`, `grok-bot-20`, `grok-bot-25`, `grok-bot-28`
- **Estimated Infra / Ops Band:** $50 - $300/mo cloud (vs $1,500-$4,000/mo startup SaaS sprawl)
- **Primary Operational Win:** Ship product analytics, usage billing, support and founder GTM fast with zero seat taxes

## Scaling B2B SaaS Company (25-250 staff, Series A-C C-Corp) ($3M - $50M ARR)
- **Core Open-Source GitHub Stack:** `twentyhq/twenty`, `getlago/lago`, `airbytehq/airbyte`, `dbt-labs/dbt-core`, `duckdb/duckdb`, `metabase/metabase`, `chatwoot/chatwoot`, `goauthentik/authentik`, `Infisical/infisical`, `langgenius/dify`
- **Paired Grok Bot Templates:** `grok-bot-25`, `grok-bot-26`, `grok-bot-27`, `grok-bot-28`
- **Estimated Infra / Ops Band:** $800 - $3,500/mo infra (vs $15,000-$45,000/mo Salesforce+Fivetran+Okta+Intercom)
- **Primary Operational Win:** Eliminate per-seat SSO/CRM/ETL taxes across RevOps, Data, Support and Security units

## E-Commerce, Wholesale & DTC Brand (5-80 staff, LLC / Corp) ($500k - $25M GMV)
- **Core Open-Source GitHub Stack:** `medusajs/medusa`, `inventree/InvenTree`, `knadh/listmonk`, `mautic/mautic`, `chatwoot/chatwoot`, `metabase/metabase`
- **Paired Grok Bot Templates:** `grok-bot-17`, `grok-bot-18`, `grok-bot-20`, `grok-bot-25`
- **Estimated Infra / Ops Band:** $150 - $800/mo (vs $2,500-$8,000/mo Shopify Plus + Klaviyo + Gorgias)
- **Primary Operational Win:** Own checkout margin, BOM/SKU inventory, bulk lifecycle email, and omnichannel ticket triage

## Independent Medical, Dental or Behavioral Clinic (PC / PLLC) ($500k - $10M)
- **Core Open-Source GitHub Stack:** `openemr/openemr`, `medplum/medplum`, `documenso/documenso`, `paperless-ngx/paperless-ngx`, `goauthentik/authentik`
- **Paired Grok Bot Templates:** `grok-bot-01`, `grok-bot-05`, `grok-bot-25`, `grok-bot-27`
- **Estimated Infra / Ops Band:** $300 - $1,500/mo HIPAA-hosted (always verify BAA & encryption at rest)
- **Primary Operational Win:** Avoid $500+/provider/mo legacy EHR lock-in while enforcing strict PHI/HIPAA isolation

## Light Manufacturing, Wholesale Distributor & Logistics Fleet (10-150 staff) ($2M - $50M)
- **Core Open-Source GitHub Stack:** `frappe/erpnext`, `inventree/InvenTree`, `traccar/traccar`, `VROOM-Project/vroom`, `Project-OSRM/osrm-backend`, `paperless-ngx/paperless-ngx`, `metabase/metabase`
- **Paired Grok Bot Templates:** `grok-bot-07`, `grok-bot-21`, `grok-bot-24`, `grok-bot-27`
- **Estimated Infra / Ops Band:** $300 - $1,500/mo (vs $5,000-$20,000/mo NetSuite + Samsara + Routific)
- **Primary Operational Win:** Full BOM/MRP inventory, real-time GPS + VRP truck routing, automated BOL/supplier-quote audits

## 501(c)(3) Nonprofit, Trade Association, Church or Training Organization ($150k - $20M budget)
- **Core Open-Source GitHub Stack:** `civicrm/civicrm-core`, `moodle/moodle`, `knadh/listmonk`, `paperless-ngx/paperless-ngx`, `metabase/metabase`
- **Paired Grok Bot Templates:** `grok-bot-18`, `grok-bot-26`, `grok-bot-27`
- **Estimated Infra / Ops Band:** $50 - $400/mo (vs $1,000-$6,000/mo Blackbaud/Salesforce Nonprofit)
- **Primary Operational Win:** Donor/member CRM, grant-ready 990 compliance archives, LMS courses and low-cost outreach
Machine-readable table: [`data/entity_archetype_stacks_8.jsonl`](../../data/entity_archetype_stacks_8.jsonl). Use **Grok Bot Template #25** to generate a customized migration and break-even TCO plan for any company.
