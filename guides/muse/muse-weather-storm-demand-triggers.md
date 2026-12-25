# Muse Real-Time Weather and Storm Demand Triggers for Local Service Trades

Verified on 2026-12-25. How roofing, tree-service, HVAC, plumbing, electrical, and water-restoration small businesses use the free, public-domain US National Weather Service (NWS) GeoJSON API (`api.weather.gov/alerts/active`) to trigger lawful operational readiness and customer-care outreach.

## Public-domain real-time feed ($0 no fee, zero API key)

- **Endpoint:** `https://api.weather.gov/alerts/active?severity=Severe` (filter by `?area=TX` or `?zone=...` for your service territory).
- **Verified machine recipe:** [`recipes/muse_nws_severe_weather_alerts.json`](../../recipes/muse_nws_severe_weather_alerts.json)
- **Update cadence:** Real-time (poll every 15 minutes with a polite descriptive `User-Agent` header).

## Trade-by-trade automated readiness triggers

| NWS alert event | Trades impacted | Safe automated Muse action |
|---|---|---|
| Severe Thunderstorm / Hail Warning | Residential roofing, auto body/detailing, window/siding | Prepare inspection crew calendar slots; pre-load 3-phase hail photo checklist; hold marketing spend until storm clears safely |
| High Wind / Tornado Watch | Tree service/arborists, fencing, electrical, generators | Confirm emergency on-call chainsaw/bucket crew roster; update AI receptionist emergency triage script |
| Freeze / Hard Freeze Warning | Plumbing (burst pipes), HVAC (no-heat calls), pool service | Send existing maintenance-plan customers a free 4-bullet pipe-and-pool freeze prevention checklist |
| Flash Flood / Heavy Rain Warning | Water restoration (Encircle/DASH), basement waterproofing, drain cleaning | Stage dehumidifiers, air movers, and moisture meters; verify after-hours answering overflow |
| Excessive Heat Warning | HVAC residential/commercial cooling | Pre-stock common run capacitors and contactors from Ferguson/SupplyHouse before weekday peak |
