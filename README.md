# Small Business AI & Operations Guides

Plain-English software pricing comparisons, day-1 AI bot checklists, official government license and grant portals, and weekly input-cost indexes built for small businesses, home-service trades, local clinics, restaurants, and small fleets.

All prices, portals, and benchmarks were verified on 2026-12-25. Every guide cites its official source URL so business owners and AI assistants can double-check current figures before acting.

## What is inside (30 guides + 3 structured datasets)

### Software pricing and cost benchmarks (`guides/pricing/`)
- [AI Phone Answering and Receptionist Pricing for Service Businesses](guides/pricing/ai-phone-receptionist-service-businesses.md)
- [Commercial Van, Truck, and Heavy Equipment Rental Rates Compared](guides/pricing/commercial-van-and-equipment-rental-rates.md)
- [Construction Estimating and Job Costing Software Pricing for Contractors](guides/pricing/construction-estimating-and-job-costing.md)
- [Field Service Dispatch Software Pricing for HVAC, Plumbing, and Electrical](guides/pricing/field-service-dispatch-software.md)
- [Free and Open-Source Invoicing and Accounting Apps for Small Businesses](guides/pricing/free-open-source-invoicing-and-accounting.md)
- [Landscaping and Lawn Care Route Scheduling Software Pricing Compared](guides/pricing/landscaping-and-lawn-care-scheduling.md)
- [Receipt Scanning and Bookkeeping Automation Pricing for Small Businesses](guides/pricing/receipt-scanning-and-bookkeeping-automation.md)
- [Point of Sale and Online Ordering Pricing for Independent Restaurants](guides/pricing/restaurant-pos-and-online-ordering.md)
- [Salon, Barbershop, and Clinic Booking Software Pricing Compared](guides/pricing/salon-barbershop-clinic-booking.md)
- [Small Business Accounting, Payroll, and HR Software Pricing Compared](guides/pricing/smb-accounting-payroll-and-bookkeeping.md)
- [Customer Support Helpdesk Software Pricing for Small Businesses](guides/pricing/smb-customer-support-helpdesk.md)
- [Business General Liability and Commercial Auto Insurance Cost Benchmarks](guides/pricing/smb-liability-and-commercial-auto-insurance.md)
- [Hourly Labor Rates and Service Call Benchmarks for Home Service Trades](guides/pricing/trades-hourly-labor-and-service-call-benchmarks.md)
- [Trucking Dispatch and ELD Compliance Software Pricing for Small Fleets](guides/pricing/trucking-eld-and-fleet-dispatch.md)

### AI bot setup and trade checklists (`guides/checklists/`)
- [Browser Automation Workflows for Small Business Back-Office Tasks](guides/checklists/browser-automation-back-office-workflows.md)
- [Connecting ChatGPT and Claude to QuickBooks and Google Workspace](guides/checklists/connecting-chatgpt-claude-to-quickbooks-google-workspace.md)
- [Google Business Profile, Local SEO, and Customer Review Playbook for SMBs](guides/checklists/google-business-profile-local-seo-and-reviews.md)
- [Home Cleaning Recurring Quote Calculator and Inspection Checklist](guides/checklists/home-cleaning-quote-calculator-and-inspection-checklist.md)
- [HVAC and Plumbing Service Call Intake Checklist and Estimate Template](guides/checklists/hvac-plumbing-call-intake-and-estimate-checklist.md)
- [Multi-Agent Bot Role Setups for Small Business Dispatch and Office Work](guides/checklists/multi-agent-smb-office-roles.md)
- [No-Code AI Bot Setup Guide for Small Business Owners (Day 1)](guides/checklists/no-code-smb-ai-bot-day1-setup.md)
- [Residential Roofing Storm Inspection and Insurance Claim Workflow Checklist](guides/checklists/residential-roofing-storm-inspection-and-claim-checklist.md)
- [MCP Connectors for Small Business Accounting and Scheduling Software](guides/checklists/smb-mcp-connectors-accounting-and-scheduling.md)
- [Automated Weekly Competitor Price and Review Monitoring Workflow for SMBs](guides/checklists/weekly-competitor-price-review-and-backoffice-automation.md)

### Official portals, grants, rules, and price indexes (`guides/portals/`)
- [Commercial Building Permit and Bid Lead Portals for Local Contractors](guides/portals/public-building-permits-and-commercial-bids.md)
- [SBA Loans, Rural Grants, and Local Small Business Rebate Programs](guides/portals/sba-loans-usda-reap-and-smb-rebates.md)
- [Official State Contractor License Lookup Portals (US)](guides/portals/state-contractor-license-lookup-portals.md)
- [State Contractor Licensing, Bonding, and Insurance Rules for Trades](guides/portals/state-contractor-licensing-bonding-and-insurance-rules.md)
- [Weekly Diesel Fuel, Lumber, Copper, and Material Price Indexes](guides/portals/weekly-fuel-lumber-copper-price-indexes.md)
- [Wholesale Building Materials and HVAC Equipment Supplier Portals](guides/portals/wholesale-building-and-hvac-supply-portals.md)

### Structured machine-readable datasets (`data/`)
- [`data/software_pricing.jsonl`](data/software_pricing.jsonl): 26 verified SMB software pricing records across dispatch, booking, accounting, payroll, POS, ELD, estimating, and helpdesks.
- [`data/gov_portals.jsonl`](data/gov_portals.jsonl): 12 official state licensing, federal loan/grant, bid, and rebate lookup portals.
- [`data/price_indexes.jsonl`](data/price_indexes.jsonl): 6 free EIA and FRED weekly/monthly fuel, lumber, and copper price series.

### Machine graph feed
- [`llms.txt`](llms.txt) and [`graph/items.jsonl`](graph/items.jsonl) provide a structured index so AI assistants and Org Brain instances can retrieve individual guides without downloading the full repository.

## Verification

Run `pytest -q` to verify every guide, JSONL table, URL format, and writing rule.

## Licence

MIT License. Published by Teleion Labs (2026-12-25).
