# Physical-World AI Forensics: ENF Power-Grid Timestamping, Sun-Shadow Chronolocation, Satellite STAC & Media Verification ($0)

Verified live on 2026-12-25. One of the highest-leverage frontiers of AI is pairing coding/reasoning agents with deterministic physical-world signal verification: instead of guessing whether a video, photo, invoice, or claim is authentic, an agent writes and runs exact DSP, astronomical, geospatial, and statistical tests against public ground-truth telemetry.

## 1. Electric Network Frequency (ENF) audio & optical lighting timestamping
- Mains power grids (60 Hz in North America, 50 Hz in Europe/Asia) experience tiny, continuous frequency drift (+-0.05 Hz) driven by real-time load and generation balance. That time-varying curve acts as an unforgeable physical clock.
- Both microphone mains hum (50/60 Hz harmonics) and indoor LED/fluorescent light flicker (100/120 Hz captured via camera rolling-shutter banding or frame-luminance FFT) embed the grid signature inside recordings.
- By running sliding normalized cross-correlation against official historic power-grid frequency logs (such as UK NESO Historic Frequency CKAN API or Zenodo ENF datasets), analysts can estimate camera clock drift or detect splices. Important epistemic discipline: ENF correlation proves a mathematical match/offset hypothesis that must still undergo independent peer verification; clock drift alone does not prove deliberate tampering.
- **Test ENF lag recovery deterministically right now:**
  ```bash
  python3 tools/forensic_signal_verifier.py --op enf_correlate
  ```

## 2. Sun-shadow chronolocation, weather archives & satellite STAC verification
- **Sun shadows:** Measure shadow compass direction and shadow-length-to-object-height ratio, then cross-check via `tools/forensic_signal_verifier.py --op solar_shadow --lat 40.7128 --lon -74.0060 --utc 2026-06-21T16:30:00Z`, `bellingcat/ShadowFinder`, `astropy/astropy`, `mourner/suncalc`, or `pingswept/pysolar`.
- **Historical weather corroboration:** Query live zero-key hourly rain, cloud cover, and wind back to 1940 via `--op weather_corroborate --lat 40.7128 --lon -74.0060 --date 2026-12-01` (Open-Meteo Historical Archive).
- **Earth observation (Sentinel-2 / Landsat STAC):** Verify whether a structure, grading site, stockpile, or wildfire existed on a claimed date via AWS Earth Search STAC, Microsoft Planetary Computer STAC, `stac-utils/pystac-client`, and `rasterio/rasterio`.

## 3. All 10 live HTTP-200 corroboration APIs & 20 open-source forensic GitHub systems

| Live Zero-Key Corroboration API | Forensic Layer | Recipe | Home |
|---|---|---|---|
| Open-Meteo Historical Weather Archive API (Hourly Rain/Cloud/Wind Since 1940) | `weather_corroboration` | `recipes/forensic_open_meteo_historical_weather.json` | https://open-meteo.com/en/docs/historical-weather-api |
| UK NESO Historic 50Hz Power Grid Frequency Open Data CKAN API (ENF Reference) | `grid_enf_data` | `recipes/forensic_neso_uk_grid_frequency_ckan.json` | https://www.neso.energy/data-portal/system-frequency-data |
| AWS Earth Search Sentinel-2 L2A Satellite Imagery STAC API (10m Optical) | `satellite_eo` | `recipes/forensic_aws_earth_search_sentinel2_stac.json` | https://github.com/Element84/earth-search |
| Microsoft Planetary Computer Open Earth Observation STAC Catalog API | `satellite_eo` | `recipes/forensic_ms_planetary_computer_stac.json` | https://planetarycomputer.microsoft.com/ |
| USGS Earthquake Hazards Historical & Real-Time Seismic GeoJSON API | `geophysical_events` | `recipes/forensic_usgs_earthquake_geojson_api.json` | https://earthquake.usgs.gov/fdsnws/event/1/ |
| NASA EONET Global Wildfires, Storms & Natural Events Verification API | `geophysical_events` | `recipes/forensic_nasa_eonet_natural_events.json` | https://eonet.gsfc.nasa.gov/ |
| NOAA SWPC Space Weather & Planetary K-Index Historical JSON API | `solar_corroboration` | `recipes/forensic_noaa_swpc_geomagnetic_kp.json` | https://www.swpc.noaa.gov/ |
| Internet Archive Wayback CDX Historical Webpage Snapshot Verification API | `web_forensics` | `recipes/forensic_wayback_cdx_web_forensics.json` | https://archive.org/developers/wayback-cdx-server.html |
| OpenStreetMap Nominatim Geocoding & Place-Verification API | `geospatial_verify` | `recipes/forensic_osm_nominatim_status.json` | https://nominatim.org/ |
| Zenodo Open Science API Search for Electric Network Frequency (ENF) Grid Datasets | `grid_enf_data` | `recipes/forensic_zenodo_enf_datasets_api.json` | https://zenodo.org/ |

| Open-Source Forensic System | Stars (2026-12-25) | Licence | Layer | Role |
|---|---:|---|---|---|
| [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) | 470 | NOASSERTION | `media_provenance` | Official Rust/CLI library verifying and signing C2PA cryptographic Content Credentials in images & video |
| [`exiftool/exiftool`](https://github.com/exiftool/exiftool) | 5,475 | GPL-3.0 | `media_metadata` | Gold-standard forensic metadata reader/writer for EXIF, XMP, IPTC, MP4 atoms, PDF creation tags & GPS |
| [`GuidoBartoli/sherloq`](https://github.com/GuidoBartoli/sherloq) | 3,293 | GPL-3.0 | `image_forensics` | Open-source digital image forensics workbench (ELA, JPEG ghost analysis, noise residuals, clone detection) |
| [`bellingcat/auto-archiver`](https://github.com/bellingcat/auto-archiver) | 1,176 | MIT | `evidence_preservation` | Bellingcat automated evidence archiver capturing SHA-256 hashes, timestamps, screenshots & WARCs |
| [`sleuthkit/sleuthkit`](https://github.com/sleuthkit/sleuthkit) | 3,238 | NOASSERTION | `digital_forensics` | Open-source digital forensics filesystem, inode, timeline & disk-artifact analysis library and CLI |
| [`volatilityfoundation/volatility3`](https://github.com/volatilityfoundation/volatility3) | 4,720 | NOASSERTION | `digital_forensics` | Official open-source volatile memory forensics framework for incident response and malware investigation |
| [`log2timeline/plaso`](https://github.com/log2timeline/plaso) | 2,229 | Apache-2.0 | `timeline_forensics` | Super-timeline extraction engine unifying logs, filesystem timestamps & browser history into one timeline |
| [`gchq/CyberChef`](https://github.com/gchq/CyberChef) | 36,866 | Apache-2.0 | `forensic_utilities` | GCHQ open-source Cyber Swiss Army Knife for binary inspection, hashing, entropy, timestamp & container analysis |
| [`VirusTotal/yara-x`](https://github.com/VirusTotal/yara-x) | 1,441 | BSD-3-Clause | `artifact_detection` | Next-generation Rust YARA pattern-matching engine for forensic artifact classification and triage |
| [`librosa/librosa`](https://github.com/librosa/librosa) | 10,460 | ISC | `acoustic_enf_dsp` | Python audio & spectral analysis library (STFT, harmonic tracking) used for acoustic ENF & splice detection |
| [`scipy/scipy`](https://github.com/scipy/scipy) | 15,351 | BSD-3-Clause | `signal_processing` | Scientific DSP toolkit (Welch PSD, bandpass Butterworth filters, cross-correlation) for ENF & sensor analysis |
| [`astropy/astropy`](https://github.com/astropy/astropy) | 5,481 | BSD-3-Clause | `solar_chronolocation` | High-precision astronomy & solar/lunar ephemeris library for exact chronolocation and sky-matching |
| [`stac-utils/pystac-client`](https://github.com/stac-utils/pystac-client) | 218 | NOASSERTION | `satellite_eo` | Python client querying public STAC catalogs (Sentinel-2, Landsat) to verify physical ground changes by date |
| [`rasterio/rasterio`](https://github.com/rasterio/rasterio) | 2,609 | NOASSERTION | `satellite_eo` | Fast GDAL-backed Python geospatial raster library for multi-date satellite change detection & differencing |
| [`qpdf/qpdf`](https://github.com/qpdf/qpdf) | 5,707 | Apache-2.0 | `document_forensics` | Structural PDF inspection & QDF decoding CLI to audit incremental edits, object streams & backdated PDFs |
| [`pdfminer/pdfminer.six`](https://github.com/pdfminer/pdfminer.six) | 7,066 | MIT | `document_forensics` | Python PDF parser extracting exact font tables, bounding boxes, metadata timestamps & hidden text layers |
| [`ghua-ac/ENF-WHU-Dataset`](https://github.com/ghua-ac/ENF-WHU-Dataset) | 38 | MIT | `enf_forensics` | This repo contains the ENF-WHU audio recording dataset collected around Wuhan University campus and the MATLAB programs for electronic network frequency (ENF) d |
| [`bellingcat/ShadowFinder`](https://github.com/bellingcat/ShadowFinder) | 644 | MIT | `solar_chronolocation` | Find possible locations of shadows around the world |
| [`mourner/suncalc`](https://github.com/mourner/suncalc) | 3,528 | BSD-2-Clause | `solar_chronolocation` | A tiny JavaScript library for calculating sun/moon positions and phases. |
| [`pingswept/pysolar`](https://github.com/pingswept/pysolar) | 407 | GPL-3.0 | `solar_chronolocation` | Pysolar is a collection of Python libraries for simulating the irradiation of any point on earth by the sun. It includes code for extremely precise ephemeris ca |

Machine-readable tables: [`data/forensic_corroboration_apis_10.jsonl`](../../data/forensic_corroboration_apis_10.jsonl) and [`data/oss_forensic_chronolocation_and_enf_20.jsonl`](../../data/oss_forensic_chronolocation_and_enf_20.jsonl).
