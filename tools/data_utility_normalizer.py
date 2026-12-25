#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib zero-key data normalization & utility CLI.

Standardizes US addresses + Census Tracts via the official US Census Geocoder,
converts GPS coordinates to County FIPS (FCC) and Elevation (USGS), decodes
17-char vehicle VINs (NHTSA), validates email-domain MX records (Cloudflare DoH),
fetches ECB FX rates (Frankfurter), public holidays (Nager.Date), daylight windows
(Sunrise-Sunset), postal codes (Zippopotam), and US healthcare NPIs (CMS NPPES).
"""
import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "data_utility_grid.json"


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["operations"] = list(raw["operations"])
    resolved["endpoints"] = dict(raw["endpoints"])
    resolved["user_agent"] = str(raw["user_agent"])
    return resolved


def clamp_axis(grid: dict, axis_name: str, value: int) -> int:
    spec = grid["axes"][axis_name]
    low = int(spec["low"])
    high = int(spec["high"])
    if value < low:
        return low
    if value > high:
        return high
    return value


def build_endpoint_url(grid: dict, op: str, params: dict) -> str:
    safe_params = {k: urllib.parse.quote(str(v)) for k, v in params.items()}
    return grid["endpoints"][op].format(**safe_params)


def fetch_json(url: str, op: str, grid: dict) -> object:
    headers = {"User-Agent": grid["user_agent"]}
    if op == "dns_mx":
        headers["Accept"] = "application/dns-json"
    else:
        headers["Accept"] = "application/json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
        raw = resp.read(grid["max_response_bytes"])
    return json.loads(raw.decode("utf-8", errors="replace"))


def summarize_result(op: str, data: object, limit: int) -> dict:
    if op == "census_address" and isinstance(data, dict):
        matches = (data.get("result") or {}).get("addressMatches") or []
        if not matches:
            return {"op": op, "matched": False}
        m = matches[0]
        coords = m.get("coordinates") or {}
        geos = m.get("geographies") or {}
        tracts = geos.get("Census Tracts") or []
        counties = geos.get("Counties") or []
        return {
            "op": op,
            "matched": True,
            "standardized_address": m.get("matchedAddress"),
            "lon": coords.get("x"),
            "lat": coords.get("y"),
            "county": counties[0].get("NAME") if counties else None,
            "county_fips": counties[0].get("GEOID") if counties else None,
            "census_tract": tracts[0].get("GEOID") if tracts else None,
        }
    if op == "fcc_fips" and isinstance(data, dict):
        res = data.get("results") or []
        first = res[0] if res else {}
        return {
            "op": op,
            "county_name": first.get("county_name"),
            "county_fips": first.get("county_fips"),
            "state_code": first.get("state_code"),
            "block_fips": first.get("block_fips"),
        }
    if op == "vin_decode" and isinstance(data, dict):
        res = (data.get("Results") or [{}])[0]
        return {
            "op": op,
            "year": res.get("ModelYear"),
            "make": res.get("Make"),
            "model": res.get("Model"),
            "body_class": res.get("BodyClass"),
            "gvwr": res.get("GVWR"),
            "fuel": res.get("FuelTypePrimary"),
            "engine_cylinders": res.get("EngineCylinders"),
        }
    if op == "dns_mx" and isinstance(data, dict):
        ans = data.get("Answer") or []
        return {"op": op, "status": data.get("Status"), "mx_records": [a.get("data") for a in ans[:limit]]}
    if op == "fx" and isinstance(data, dict):
        rates = data.get("rates") or {}
        keys = sorted(rates.keys())[:limit]
        return {"op": op, "base": data.get("base"), "date": data.get("date"), "sample_rates": {k: rates[k] for k in keys}}
    if op == "holidays" and isinstance(data, list):
        return {"op": op, "count": len(data), "holidays": [{"date": h.get("date"), "name": h.get("localName")} for h in data[:limit]]}
    if op == "daylight" and isinstance(data, dict):
        res = data.get("results") or {}
        return {"op": op, "sunrise_utc": res.get("sunrise"), "sunset_utc": res.get("sunset"), "day_length_sec": res.get("day_length")}
    if op == "npi" and isinstance(data, dict):
        provs = data.get("results") or []
        return {"op": op, "count": len(provs), "providers": [{"npi": p.get("number"), "type": p.get("enumeration_type")} for p in provs[:limit]]}
    return {"op": op, "data": data}


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Zero-key official data normalization & utility CLI.")
    parser.add_argument("--op", choices=grid["operations"], required=True)
    parser.add_argument("--address", type=str, default="1600 Pennsylvania Ave NW, Washington, DC 20500")
    parser.add_argument("--lat", type=str, default="30.2672")
    parser.add_argument("--lon", type=str, default="-97.7431")
    parser.add_argument("--country", type=str, default="US")
    parser.add_argument("--code", type=str, default="78701")
    parser.add_argument("--vin", type=str, default="1FTFW1E84NFA00001")
    parser.add_argument("--domain", type=str, default="teleionlabs.com")
    parser.add_argument("--base", type=str, default="USD")
    parser.add_argument("--year", type=int, default=grid["default_year"])
    parser.add_argument("--city", type=str, default="Austin")
    parser.add_argument("--state", type=str, default="TX")
    parser.add_argument("--limit", type=int, default=grid["max_list_items"])
    args = parser.parse_args(argv)

    limit = clamp_axis(grid, "max_list_items", args.limit)
    params = {
        "address": args.address,
        "lat": args.lat,
        "lon": args.lon,
        "country": args.country.lower() if args.op == "postal" else args.country.upper(),
        "code": args.code,
        "vin": args.vin,
        "domain": args.domain,
        "base": args.base.upper(),
        "year": args.year,
        "city": args.city,
        "state": args.state.upper(),
        "limit": limit,
    }
    url = build_endpoint_url(grid, args.op, params)
    data = fetch_json(url, args.op, grid)
    summary = summarize_result(args.op, data, limit)
    print(json.dumps(summary, indent=grid["json_indent"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
