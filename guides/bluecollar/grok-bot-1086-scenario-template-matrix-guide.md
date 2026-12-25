# The 1086-Blueprint Grok Bot Template Matrix (40 Trades x 21 SMB Verticals x 17 Functional Units x 8 Entities)

Verified on 2026-12-25. Built on top of our 28 full-length copy-paste Grok Bot templates (`templates/grok-bots/grok-bot-01..28*.md`), our grid-governed pure-stdlib compiler (`tools/template_matrix_compiler.py`) generates **1,086 distinct, domain-grounded Grok Bot prompt blueprints**:

- **600 Blue-Collar & Esoteric Trade Templates** (40 trades from septic, HVAC, gravel, concrete, hydrovac, and well drilling to NFPA-96 hood cleaning, backflow testing, roll-off dumpsters, mobile welding, radon, and marine seawalls x 15 operational scenarios).
- **252 SMB Vertical Templates** (21 local business verticals from auto shops, dental/medical clinics, salons, and restaurants to law firms, accounting, daycares, and e-commerce x 12 scenarios).
- **170 Corporate Functional-Unit Templates** (17 department & vertical GitHub system tracks x 10 automation/TCO/due-diligence scenarios).
- **64 Entity-Archetype Executive Templates** (8 company types from solo trade LLC to Series A-C SaaS and 501(c)(3) nonprofits x 8 architecture/governance scenarios).

## Instant CLI search
```bash
python3 tools/template_matrix_compiler.py --search "septic" --limit 10
python3 tools/template_matrix_compiler.py --search "gravel" --limit 10
python3 tools/template_matrix_compiler.py --search "SaaS" --limit 10
```

Machine-readable library: [`data/grok_bot_template_library_1086.jsonl`](../../data/grok_bot_template_library_1086.jsonl).
