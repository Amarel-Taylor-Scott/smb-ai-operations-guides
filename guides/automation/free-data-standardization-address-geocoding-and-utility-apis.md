# 22 Verified Zero-Key Data Standardization, US Census Address Geocoding & Utility APIs ($0)

Verified live HTTP 200 on 2026-12-25. Small businesses, SaaS teams, and AI agents routinely burn $200 to $2,000+/month on commercial address-validation, geocoding, VIN-decoding, FX, holiday, email-MX, and weather APIs when official government and open-infrastructure endpoints provide the same ground-truth standardization at $0 with zero API key.

## Flagship workflow: US Census Bureau Single & 10,000-Row Batch Address Standardization ($0)
- **Single address + Census Tract + County FIPS:**
  ```bash
  python3 tools/data_utility_normalizer.py --op census_address --address "1600 Pennsylvania Ave NW, Washington, DC 20500"
  ```
- **10,000-row batch CSV upload (clean an entire CRM or prospect list in one free HTTP POST!):**
  Format CSV with 5 columns (`Unique ID, Street Address, City, State, ZIP`, no header) and post to:
  ```bash
  curl --form addressFile=@addresses.csv --form benchmark=Public_AR_Current \
    https://geocoding.geo.census.gov/geocoder/locations/addressbatch -o standardized_out.csv
  ```
- Pair with `--op fcc_fips` (GPS pin to County FIPS), `--op elevation` (USGS elevation in feet for septic/grading/drainage), `--op vin_decode` (official NHTSA 17-char VIN specs), `--op dns_mx` (Cloudflare DoH MX check before cold email), `--op fx` (ECB daily FX), `--op holidays` (100+ countries), `--op daylight` (exact local sunset for outdoor crews), and `--op npi` (CMS healthcare providers).

## All 22 empirically verified HTTP-200 zero-key utility APIs

| Official Zero-Key Utility API | Category | Replaces Paid API | Verified Home |
|---|---|---|---|
| US Census Bureau Single & 10k-Batch Address Standardizer & Geocoder | `address_geocoding` | SmartyStreets / Lob / Google Address Validation ($50-$500+/mo) | https://geocoding.geo.census.gov/geocoder/ |
| US Census Bureau Address-to-Tract, Block & County FIPS Geographies API | `address_geocoding` | Paid demographic & census-tract enrichment brokers | https://geocoding.geo.census.gov/geocoder/ |
| US FCC Coordinate-to-County FIPS & Census Block Area API | `address_geocoding` | Paid reverse-geocoding county lookup APIs | https://geo.fcc.gov/api/census/ |
| Zippopotam.us 60-Country Postal/ZIP Code Normalizer API | `address_geocoding` | Paid ZIP-to-city/state database subscriptions | https://api.zippopotam.us/ |
| UK Postcodes.io Official Postcode Standardizer & Geocode API | `address_geocoding` | Paid UK PAF postcode lookup licences | https://postcodes.io/ |
| France BAN (Base Adresse Nationale) Official Address Standardizer API | `address_geocoding` | Paid French address autocomplete APIs | https://adresse.data.gouv.fr/api-doc/adresse |
| Komoot Photon OpenStreetMap Fast Address Autocomplete & Geocode API | `address_geocoding` | Google Places Autocomplete per-session billing | https://photon.komoot.io/ |
| USGS National Map Elevation Point Query Service (Feet/Meters) | `address_geocoding` | Google Elevation API paid quota | https://apps.nationalmap.gov/epqs/ |
| Nager.Date 100+ Country Official Public Holidays JSON API | `time_calendar` | AbstractAPI / Calendarific paid holiday APIs | https://date.nager.at/ |
| TimeAPI.io Coordinate-to-IANA-Timezone & Local Time API | `time_calendar` | Google Time Zone API per-call fees | https://timeapi.io/ |
| Sunrise-Sunset Official Solar Daylight Window JSON API (Field Crews) | `time_calendar` | Paid field-daylight / solar ephemeris APIs | https://sunrise-sunset.org/api |
| Frankfurter ECB Official Daily & Historical FX Currency Conversion API | `currency_econ` | Fixer.io / CurrencyLayer / OpenExchangeRates paid tiers | https://www.frankfurter.app/ |
| US Treasury Official Quarterly Currency Exchange Rates API | `currency_econ` | Manual IRS/accounting FX lookups | https://fiscaldata.treasury.gov/ |
| US NHTSA vPIC Official 17-Char Vehicle VIN Decoder API (Year/Make/Engine/GVWR) | `vehicle_fleet` | Paid VIN-decoding APIs ($0.10-$0.50/VIN) | https://vpic.nhtsa.dot.gov/api/ |
| US NHTSA Official Vehicle Safety Recalls Lookup API | `vehicle_fleet` | Manual OEM recall checks at auto shops | https://www.nhtsa.gov/recalls |
| US CMS NPPES National Provider Identifier (NPI) Healthcare Registry API 2.1 | `compliance_entity` | Paid healthcare provider verification lists | https://npiregistry.cms.hhs.gov/ |
| Verisign Official RDAP .com Domain Registration JSON API (WHOIS Successor) | `domain_dns_email` | Paid WHOIS JSON API subscriptions | https://about.rdap.org/ |
| Cloudflare DNS-over-HTTPS (DoH) MX/SPF/DMARC Email Validation JSON API | `domain_dns_email` | ZeroBounce / NeverBounce basic domain-MX checks | https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/make-api-requests/dns-json/ |
| US NWS Coordinate-to-Hourly Weather Forecast Grid Endpoint | `weather_site` | Paid US commercial weather forecast APIs | https://www.weather.gov/documentation/services-web-api |
| Open-Meteo Free Hourly Rain/Wind/Temp Concrete & Roofing Weather API | `weather_site` | Paid hyperlocal rain/wind API subscriptions | https://open-meteo.com/ |
| NOAA CO-OPS Official Tides & Currents API (Marine Dock & Seawall Ops) | `weather_site` | Paid marine tide-table feeds | https://api.tidesandcurrents.noaa.gov/api/prod/ |
| USGS National Water Information System Live Streamflow & Flood API | `weather_site` | Paid flood/hydrology sensor feeds | https://waterservices.usgs.gov/ |

Machine-readable table: [`data/zero_key_utility_normalization_apis_22.jsonl`](../../data/zero_key_utility_normalization_apis_22.jsonl).
