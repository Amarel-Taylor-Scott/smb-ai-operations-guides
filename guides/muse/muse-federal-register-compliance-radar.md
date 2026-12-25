# Muse Daily Federal Register Compliance Radar for Small Businesses (OSHA, EPA, FMCSA, SBA)

Verified on 2026-12-25. Small businesses rarely hear about federal rule changes until fines or supply shocks hit. The US Federal Register provides a free, public-domain JSON API (`federalregister.gov/api/v1/documents.json`, $0 no fee, zero API key) that Muse bots poll every morning.

## High-signal agency slugs for SMB trades

| Agency slug | Affected small businesses | What to watch |
|---|---|---|
| `occupational-safety-and-health-administration` | Construction, roofing, tree service, auto shops, manufacturing | Heat-illness rules, fall-protection updates, recordkeeping thresholds |
| `environmental-protection-agency` | HVAC (A2L / HFC refrigerant phase-down), pest control, auto body | R-410A allocation cuts, pesticide labeling updates, lead-paint RRP rules |
| `federal-motor-carrier-safety-administration` | Trucking fleets, movers, towing companies | ELD technical specs, broker bond rules, hours-of-service updates |
| `small-business-administration` | All small businesses | SBA 7(a)/504/Microloan size standards, disaster loan declarations |

## Verified machine recipe

Use [`recipes/muse_federal_register_smb_rules.json`](../../recipes/muse_federal_register_smb_rules.json) (`HTTP 200` verified `2026-12-25`) to pull `title`, `type`, `abstract`, `document_number`, `html_url`, and `publication_date` cleanly each morning.
