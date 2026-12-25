# Wayback Machine CDX & Common Crawl Time-Machine Intelligence Tricks (Zero API Key)

Verified live HTTP 200 on 2026-12-25. Most analysts look only at today's webpage, missing 5 years of historical pricing hikes, removed features, deleted public CSVs, and shifted competitor promises. The Internet Archive Wayback CDX API (`web.archive.org/cdx/search/cdx`) and Common Crawl Index (`index.commoncrawl.org/collinfo.json`) expose decades of public web history as clean JSON with zero API key.

## Five practical zero-key time-machine workflows
1. **SaaS price-inflation auditing:** Query `cdx?url=vendor.com/pricing*&output=json&filter=statuscode:200&collapse=timestamp:6` to pull one clean snapshot per month across 2019 to 2026 and measure true price creep before signing multi-year contracts.
2. **Recovering vanished `.gov` permit & fee-schedule PDFs:** Query `cdx?url=city.gov/*&filter=mimetype:application/pdf&collapse=urlkey&limit=50` when municipal portals redesign and break old links.
3. **Tracking `robots.txt` & AI crawler policy shifts:** Collapse by `digest` on `url=domain.com/robots.txt` to see exact dates sites changed crawler permissions.
4. **Historical positioning & guarantee diffs:** Compare a competitor's 2022 landing page against 2026 to see which claims survived real customer churn and which were quietly dropped.
5. **Pre-digitization trade & engineering manuals:** Query Internet Archive Lucene (`archive.org/advancedsearch.php?q=mediatype:texts+AND+...&output=json`) for classic HVAC, plumbing, electrical, concrete, and mechanical tables.
