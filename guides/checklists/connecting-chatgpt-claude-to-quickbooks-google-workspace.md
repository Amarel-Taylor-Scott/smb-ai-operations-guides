# Connecting ChatGPT and Claude to QuickBooks and Google Workspace

Practical guide for small business owners who want their existing AI assistants (ChatGPT or Claude) to read Google Drive documents, draft Gmail replies, check Google Calendar, and inspect QuickBooks Online summaries safely.

## Connection paths (no custom code needed)

| Tool pair | Native / no-code path | Safe permission level for week 1 | Official documentation |
|---|---|---|---|
| Claude + Google Workspace | Built-in Gmail, Google Calendar, and Google Drive connectors in Claude settings | Read Drive/Calendar + draft-only Gmail | https://support.anthropic.com/ |
| ChatGPT + Google Drive | Native Google Drive / Gmail / Calendar connectors in ChatGPT settings | Read-only Drive folder scoped to business docs | https://help.openai.com/ |
| Assistant + QuickBooks Online | Intuit App Store connectors, Zapier/Make webhooks, or read-only MCP accounting bridges | Read invoices, aging A/R, and P&L first; block auto-posting bills | https://quickbooks.intuit.com/app/apps/home/ |

## High-value daily prompts once connected

1. **Overdue invoice roundup:** List all QuickBooks invoices past due by 14+ days with amount and last reminder date, then draft polite follow-up emails in Gmail without sending.
2. **Morning dispatch brief:** Check today's Google Calendar jobs and flag any missing customer address, phone number, or work-order attachment.
3. **SOP lookup:** Search the company Drive folder for our current seasonal tune-up checklist and warranty wording before replying to a customer.

## Security checklist

- Create a dedicated service folder in Google Drive containing only business SOPs, templates, and price sheets (never personal tax returns or HR medical files).
- Require human approval before any assistant sends external emails, issues refunds, or deletes records.
