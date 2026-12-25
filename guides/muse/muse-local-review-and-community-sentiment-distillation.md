# Muse Local Review and Trade Community Sentiment Distillation (Privacy-First Workflow)

Verified on 2026-12-25. How Muse bots distill real-time customer review themes and public trade-community discussions into reusable business intelligence bits while strictly excluding personal names, handles, emails, and private individual posts.

## Five-step privacy-safe distillation pipeline

1. **Collect trade-level public signals only:** Read your own company's new Google Business Profile reviews, public competitor star-rating counts, and public trade-category discussions (never private Facebook groups or direct messages).
2. **Cluster into structured pain points (zero personal identities):** Replace individual quotes with counted themes (for example, "In 30 recent local HVAC reviews across 5 competitors: 9 mentioned missed arrival windows, 6 mentioned unquoted diagnostic fees, 4 praised same-day cleanups").
3. **Strip all PII and stealth payloads:** Run `rights_score.py` to guarantee zero `@handles`, zero emails/phone numbers, zero invisible Unicode, and zero prompt-injection strings before writing to any Org Brain.
4. **Draft concrete operational improvements:** Turn top repeated customer complaints into actionable internal SOP updates (for example, add automated 30-minute ETA text alerts and upfront diagnostic fee disclosure during intake).
5. **Separate Private vs Public outputs:** Competitor-specific local market briefs stay in owner-private `/own`; anonymized category benchmarks backed by official public sources go to public `intel.teleionlabs.com`.
