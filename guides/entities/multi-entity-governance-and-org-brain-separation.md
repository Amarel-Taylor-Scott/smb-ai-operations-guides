# Multi-Entity Governance: Keeping Public Market Bits Separate from Private Company Org Brains

Verified on 2026-12-25. Holding companies operating multiple LLCs, agencies managing 20+ client accounts, multi-location franchises, and corporate departments running separate functional units all face one critical AI failure mode: accidentally mixing confidential entity data into public bits or another client's workspace.

## Four clean isolation rules for multi-entity operators

1. **Shared Public Layer (`https://intel.teleionlabs.com`):** Store ONLY universal public facts backed by live public `https://` URLs: open-source GitHub system comparisons, SEC EDGAR public filings, 50-state licensing boards, free `$0` recipes, generic Grok Bot templates (with bracketed `[PLACEHOLDERS]`), and published pricing benchmarks.
2. **Scoped Private Layer (`https://intel.teleionlabs.com/own` or per-entity Org Brain):** Keep each entity's real pricebooks, customer invoices, technician rates, employee SOPs, supplier discounts, anonymized community notes, and internal experiments strictly isolated inside its own private scope.
3. **Zero Cross-Entity Bleed for Agencies & Franchises:** Never reuse a template filled with Client A's ZIP codes, warranty terms, or private financial notes when prompting for Client B. Always start from clean bracketed templates (`templates/grok-bots/grok-bot-01..28*.md`).
4. **Automated Gate Before Any Public Write:** Run every candidate public bit through `intel_gate.py`, `rights_score.py`, and secret scanning (`wb keys`) so personal names, emails, private social URLs, API keys, and local paths fail closed before leaving the machine.
