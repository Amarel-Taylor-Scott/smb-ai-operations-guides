# Startup, SaaS & Open-Source Ecosystem Competitive Intelligence Radar

Verified on 2026-12-25. Founders, product teams, and SMB buyers can track real SaaS market shifts every week without buying expensive analyst subscriptions by combining four verifiable public signals:

1. **Real Startup Launch Velocity (`recipes/entity_hn_launch_startups_api.json`):** Monitor Launch HN stories weekly to see which B2B workflows, vertical niches, and pricing models new technical founders are attacking right now.
2. **Open-Source GitHub Adoption & Commit Cadence (`tools/entity_and_repo_scout.py --mode github_topic`):** Track star velocity, latest `pushed_at` date, open-issue health, and licence shifts across the 56 open-source business systems (`data/github_business_systems_56.jsonl`). Rapid adoption in an open-source repo (`twentyhq/twenty`, `n8n-io/n8n`, `PostHog/posthog`, `documenso/documenso`) signals buyer anger at incumbent SaaS pricing.
3. **Public Incumbent Financial Benchmarks (`data/public_company_sec_benchmarks.jsonl`):** Compare quarterly SEC EDGAR XBRL disclosures for Intuit, HubSpot, Procore, Salesforce, ServiceNow, Cloudflare, and Toast against SMB price-hike trackers (`data/hidden_traps.jsonl`).
4. **Structured Competitive Teardowns (`templates/grok-bots/grok-bot-28-startup-launch-and-saas-competitive-teardown.md`):** Feed 3 to 5 live launches + their open-source alternatives into Template #28 to extract ICP, pricing anchor, switching friction, and underserved gaps cleanly.
