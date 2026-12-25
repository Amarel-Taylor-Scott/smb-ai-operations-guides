# MCP Connectors for Small Business Accounting and Scheduling Software

Model Context Protocol (MCP) lets AI assistants such as Claude Desktop, Claude Web, and MCP-compatible agents call tools in business apps using one open standard instead of brittle copy-paste.

## Official standard and registries

- Open MCP specification and reference servers: https://modelcontextprotocol.io/
- Official reference server repository (Filesystem, Google Drive, Git, Fetch, Memory): https://github.com/modelcontextprotocol/servers
- Public Teleion Intel directory of MCP servers and business bits: https://intel.teleionlabs.com/mcp

## Practical SMB connector categories

| Business system | What an MCP server exposes | Recommended safety mode |
|---|---|---|
| Accounting (QuickBooks Online, Xero, Wave exports) | List unpaid invoices, customer balances, expense categories, monthly P&L summaries | Read-only token first; human confirmation for creating/voiding invoices |
| Scheduling & Calendar (Google Calendar, Calendly, Square) | Read free slots, summarize next day's bookings, create tentative holds | Allow read + tentative hold; confirm final bookings with staff |
| Email & Helpdesk (Gmail, Outlook, Help Scout, Crisp) | Search customer threads, pull order history, create reply drafts | Draft-only permission until 2 weeks of clean accuracy |
| Shared Company Knowledge (Org Brain / Drive) | Instant search over pricing sheets, trade checklists, vendor portals, and past answers | Read-write for verified SOP updates with audit log |

## 4 questions to ask before enabling any third-party MCP server

1. Is the source code public and actively maintained, or an official vendor server?
2. Does it support OAuth scoped permissions (read-only) instead of asking for full admin passwords?
3. Are credentials stored locally or in an encrypted secret store rather than plaintext chat prompts?
4. Does every write action (sending email, charging a card, editing an invoice) log who triggered it?
