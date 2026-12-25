# Browser Automation Workflows for Small Business Back-Office Tasks

Small businesses rely on legacy supplier portals, utility billing sites, municipal permit sites, and insurance portals that offer no API. Browser automation (computer-use agents or Playwright scripts) bridges these portals safely.

## Top 5 back-office browser jobs suited for SMBs

1. **Monthly supplier invoice download:** Log into wholesale supply portals (HVAC, plumbing, building materials), download last month's PDF invoices, and file them by job number for bookkeeping.
2. **Certificate of Insurance (COI) & license expiration checks:** Open state contractor license lookup portals monthly to confirm active status and bond dates for all active subcontractors.
3. **Permit status monitoring:** Check municipal permit dashboards each morning for status changes (plan review -> approved -> inspection scheduled) and log updates into the job tracker.
4. **Warranty registration:** Submit installed HVAC serial numbers and customer addresses into manufacturer warranty portals so homeowners keep full 10-year parts coverage.
5. **Competitor price & review snapshot:** Capture public service-call fees and recent Google Business Profile review counts once a week into a tracking sheet.

## Guardrails that prevent costly errors

- Run browser automation in read/download mode first; require a human click on any payment, wire, or binding legal submission.
- Store portal logins in a password manager or scoped browser profile, never in plain text inside prompts or version control.
- Respect website terms of service and rate limits; never automate past CAPTCHAs or anti-bot challenges (pause and hand off to a human).
- Save a timestamped screenshot and downloaded PDF receipt for every completed filing.
