# Consent-First Facebook Group Membership Questions, Safe Community Intake & Human-Paced Social Autoposting

Verified live on 2026-12-25. Community admins frequently turn Facebook Group Membership Questions into a lead-magnet funnel, while operators also want consistent social publishing across Facebook Groups, Pinterest, X, and LinkedIn without getting accounts restricted or violating member privacy.

## Hard privacy and compliance rule
- Never scrape member profiles or harvest unconsented emails from groups you do not administer, and never publish any member's personal details to a shared or public Org Brain.
- Only collect an email when a group member explicitly opts in (for example, Question #3: "Optional: Enter your email and type YES to receive our free trade checklist; unsubscribe anytime") and run double-opt-in confirmation before sending marketing drips.

## Why direct opt-in webhooks beat brittle browser extensions
- Many operators start with paid Chrome extensions that read pending-member answers inside the browser DOM. Those extensions break whenever Facebook changes CSS classes and risk automated-activity flags if run aggressively.
- **Safer zero-extension pattern:** Put a single clean lead-magnet link in the Group Description and Pinned Welcome Post pointing straight to your own self-hosted opt-in form (`knadh/listmonk`, `mautic/mautic`, `Amarel-Taylor-Scott/leadova`, or an `n8n-io/n8n` webhook). Generate the schema deterministically:
  ```bash
  python3 tools/creative_pipeline_composer.py --op consent_intake --topic "HVAC shop owners"
  ```

## Empirical anti-ban & reach invariants for Facebook Groups and Pinterest
1. **Link-free main post invariant (`Amarel-Taylor-Scott/human-pace-social-autoposter`):** Empirical review of 4,800+ public community posts showed main posts carrying external links suffer severe reach suppression. Post a pure discussion hook in the main body, place the resource link in the first comment only when group rules allow it, and gate every publish behind an operator approval queue.
2. **Anti-ban policy brain (`Amarel-Taylor-Scott/postguard`):** Enforce account warm-up ramps, local active hours, rolling daily caps, trigram near-duplicate blocks, and never-repost ledgers before touching any posting surface.
3. **Self-hosted social & email stack ($0 SaaS):** Pair `gitroomhq/postiz-app` (44k+ stars, scheduling), `Amarel-Taylor-Scott/pinterest-pin-studio` (1000x1500 SVG pins + 180m board cooldown), `knadh/listmonk` (high-throughput newsletters), `mautic/mautic` (drip automation), and `Amarel-Taylor-Scott/sponsoragent` (sponsorship audits).
