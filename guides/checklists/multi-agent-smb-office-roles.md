# Multi-Agent Bot Role Setups for Small Business Dispatch and Office Work

Instead of one mega-prompt that mixes phone answering, accounting, and scheduling, split office automation into four clear roles with narrow permissions and explicit handoffs.

## Four standard SMB bot roles

| Role | Primary job | Allowed inputs | Allowed outputs (guardrail) | Handoff trigger |
|---|---|---|---|---|
| 1. Receptionist Bot | Answer web chat, SMS, and missed-call follow-ups; capture intake fields | Business hours, service area, standard trip fee, intake checklist | Draft or send standard intake questions; create unconfirmed lead record | Emergency safety issue, angry customer, or custom quote over threshold |
| 2. Dispatcher Bot | Group confirmed jobs by ZIP code and skill; check technician calendars | Live schedule, tech certifications, job duration estimates, drive times | Propose next-day route sheet and customer ETA text drafts | Double-booking conflict, parts backorder, or crew call-out |
| 3. Bookkeeper Bot | Match supplier receipts to job numbers; flag unpaid invoices > 14 days | Bank feed exports, receipt inbox, invoice aging report | Categorized draft entries and polite reminder drafts | Discrepancy over $50, tax filing, or vendor payment approval |
| 4. Supervisor Bot | Audit the other three roles daily; produce a 1-page morning owner digest | Logs of missed calls, unconfirmed jobs, overdue A/R, negative reviews | Single morning checklist sent to the owner with top 3 decisions | Any safety escalation, refund request, or unresolved customer complaint |

## Rollout order

Start with Role 1 (Receptionist) and Role 4 (Supervisor digest) in week 1. Add Role 3 (Bookkeeper draft matching) in week 3 and Role 2 (Dispatcher route proposal) in week 5 once intake data is clean.
