#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib deterministic physical-world forensic signal verifier.

Operations:
- enf_correlate: sliding normalized Pearson cross-correlation matching an extracted
  Electric Network Frequency (ENF) trace against a reference power-grid series to
  recover exact clock lag in seconds and correlation score r.
- benford: Benford's Law first-digit forensic audit with Mean Absolute Deviation (MAD)
  and Nigrini conformity band across financial, invoice, bid, or telemetry numbers.
- solar_shadow: spherical-astronomy solar elevation, azimuth, shadow compass direction,
  and shadow-length-to-object-height ratio for outdoor photo/video chronolocation.
- weather_corroborate: live zero-key Open-Meteo Historical Archive API corroboration
  of hourly temperature, precipitation, cloud cover, and wind for a given lat/lon/date.
"""
import argparse
import datetime
import json
import math
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "forensic_verifier_grid.json"


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["math"] = dict(raw["math_constants"])
    resolved["demo_enf"] = dict(raw["demo_enf"])
    resolved["defaults"] = dict(raw["defaults"])
    resolved["endpoints"] = dict(raw["endpoints"])
    resolved["user_agent"] = str(raw["user_agent"])
    return resolved


def pearson_r(xs: list, ys: list, eps: float) -> float:
    n = len(xs)
    if n == 0 or n != len(ys):
        return 0.0
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    dx = math.sqrt(sum((a - mx) * (a - mx) for a in xs))
    dy = math.sqrt(sum((b - my) * (b - my) for b in ys))
    denom = dx * dy
    if denom <= eps:
        return 0.0
    return num / denom


def correlate_enf_series(reference: list, sample: list, grid: dict) -> dict:
    n_ref = len(reference)
    n_sam = len(sample)
    eps = float(grid["math"]["eps"])
    dec = int(grid["round_decimals"])
    if n_sam == 0 or n_ref < n_sam:
        return {"op": "enf_correlate", "matched": False, "reason": "reference_shorter_than_sample"}
    best_lag = 0
    best_r = -1.0
    second_r = -1.0
    max_start = n_ref - n_sam + 1
    for lag in range(max_start):
        r = pearson_r(reference[lag : lag + n_sam], sample, eps)
        if r > best_r:
            second_r = best_r
            best_r = r
            best_lag = lag
        elif r > second_r:
            second_r = r
    return {
        "op": "enf_correlate",
        "matched": True,
        "reference_samples": n_ref,
        "clip_samples": n_sam,
        "candidate_alignments_tested": max_start,
        "best_offset_samples": best_lag,
        "best_pearson_r": round(best_r, dec),
        "runner_up_pearson_r": round(second_r, dec),
        "margin_over_runner_up": round(best_r - second_r, dec),
    }


def make_synthetic_enf_demo(grid: dict) -> tuple:
    p = grid["demo_enf"]
    ref = []
    for t in range(int(p["ref_len"])):
        hz = (
            float(p["nominal_hz"])
            + float(p["drift_amp_a"]) * math.sin(t / float(p["period_a"]))
            + float(p["drift_amp_b"]) * math.cos(t / float(p["period_b"]))
            + float(p["drift_amp_c"]) * math.sin(t / float(p["period_c"]))
        )
        ref.append(hz)
    off = int(p["true_offset"])
    clip_len = int(p["clip_len"])
    clip = [
        ref[off + i] + float(p["clip_noise_amp"]) * math.cos(i / float(p["clip_noise_period"]))
        for i in range(clip_len)
    ]
    return ref, clip


def benford_audit(values: list, grid: dict) -> dict:
    m = grid["math"]
    digits = list(m["digits_range"])
    base = float(m["benford_base"])
    dec = int(grid["round_decimals"])
    counts = {d: 0 for d in digits}
    valid = 0
    for val in values:
        av = abs(float(val))
        if av <= 0.0:
            continue
        s = f"{av:.12e}"
        lead = int(s[0])
        if lead in counts:
            counts[lead] += 1
            valid += 1
    if valid == 0:
        return {"op": "benford", "valid_count": 0, "conformity": "insufficient_data"}
    table = []
    abs_diffs = []
    for d in digits:
        exp_p = math.log(1.0 + 1.0 / d, base)
        obs_p = counts[d] / valid
        diff = abs(obs_p - exp_p)
        abs_diffs.append(diff)
        table.append({
            "digit": d,
            "count": counts[d],
            "observed": round(obs_p, dec),
            "expected": round(exp_p, dec),
            "abs_diff": round(diff, dec),
        })
    mad = sum(abs_diffs) / len(digits)
    if mad <= float(m["mad_close_max"]):
        band = "close_conformity"
    elif mad <= float(m["mad_acceptable_max"]):
        band = "acceptable_conformity"
    elif mad <= float(m["mad_marginal_max"]):
        band = "marginally_acceptable"
    else:
        band = "nonconforming_investigate"
    return {
        "op": "benford",
        "valid_count": valid,
        "mad": round(mad, dec),
        "conformity": band,
        "digits": table,
    }


def solar_shadow_geometry(lat: float, lon: float, iso_utc: str, grid: dict) -> dict:
    m = grid["math"]
    dec = int(grid["round_decimals"])
    dt = datetime.datetime.fromisoformat(iso_utc.replace("Z", "+00:00")).astimezone(datetime.timezone.utc)
    doy = dt.timetuple().tm_yday
    full_deg = float(m["full_circle_deg"])
    half_deg = float(m["half_circle_deg"])
    rad = math.pi / half_deg

    b_rad = (full_deg / float(m["days_per_year"])) * (doy - float(m["solstice_offset_days"])) * rad
    decl_deg = float(m["axial_tilt_deg"]) * math.sin(b_rad)
    eot_min = (
        float(m["eot_b_coeff"]) * math.sin(float(m["two_factor"]) * b_rad)
        - float(m["eot_sin_coeff"]) * math.cos(b_rad)
        - float(m["eot_cos_coeff"]) * math.sin(b_rad)
    )
    utc_hours = dt.hour + dt.minute / float(m["minutes_per_hour"]) + dt.second / float(m["seconds_per_hour"])
    solar_time_hr = utc_hours + (lon / float(m["deg_per_hour"])) + (eot_min / float(m["minutes_per_hour"]))
    hour_angle_deg = float(m["deg_per_hour"]) * (solar_time_hr - float(m["solar_noon_hours"]))

    lat_r = lat * rad
    decl_r = decl_deg * rad
    ha_r = hour_angle_deg * rad
    sin_el = math.sin(lat_r) * math.sin(decl_r) + math.cos(lat_r) * math.cos(decl_r) * math.cos(ha_r)
    sin_el = max(-1.0, min(1.0, sin_el))
    el_rad = math.asin(sin_el)
    el_deg = el_rad / rad

    cos_az = (math.sin(decl_r) - math.sin(lat_r) * sin_el) / max(float(m["eps"]), math.cos(lat_r) * math.cos(el_rad))
    cos_az = max(-1.0, min(1.0, cos_az))
    az_deg = math.acos(cos_az) / rad
    if hour_angle_deg > 0.0:
        az_deg = full_deg - az_deg
    shadow_bearing = (az_deg + half_deg) % full_deg
    shadow_ratio = round(1.0 / math.tan(el_rad), dec) if el_deg >= float(m["min_elevation_deg"]) else None

    return {
        "op": "solar_shadow",
        "lat": lat,
        "lon": lon,
        "utc_timestamp": dt.isoformat(),
        "solar_elevation_deg": round(el_deg, dec),
        "solar_azimuth_deg": round(az_deg, dec),
        "shadow_compass_bearing_deg": round(shadow_bearing, dec),
        "shadow_length_per_unit_height": shadow_ratio,
        "daylight": el_deg > 0.0,
    }


def weather_corroborate(lat: float, lon: float, date_str: str, grid: dict) -> dict:
    url = grid["endpoints"]["open_meteo_archive"].format(
        lat=urllib.parse.quote(str(lat)),
        lon=urllib.parse.quote(str(lon)),
        date=urllib.parse.quote(date_str),
    )
    req = urllib.request.Request(url, headers={"User-Agent": grid["user_agent"], "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
        data = json.loads(resp.read(grid["max_response_bytes"]).decode("utf-8", errors="replace"))
    hourly = data.get("hourly") or {}
    times = hourly.get("time") or []
    temps = hourly.get("temperature_2m") or []
    precs = hourly.get("precipitation") or []
    clouds = hourly.get("cloud_cover") or []
    winds = hourly.get("wind_speed_10m") or []
    cap = int(grid["max_hourly_rows"])
    rows = []
    for i in range(min(cap, len(times))):
        rows.append({
            "utc_hour": times[i],
            "temp_c": temps[i] if i < len(temps) else None,
            "precip_mm": precs[i] if i < len(precs) else None,
            "cloud_pct": clouds[i] if i < len(clouds) else None,
            "wind_kmh": winds[i] if i < len(winds) else None,
        })
    return {
        "op": "weather_corroborate",
        "source": "open-meteo-historical-archive",
        "lat": lat,
        "lon": lon,
        "date": date_str,
        "hourly_sample": rows,
    }


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Grid-governed physical-world forensic signal verifier.")
    parser.add_argument("--op", choices=["enf_correlate", "benford", "solar_shadow", "weather_corroborate"], required=True)
    parser.add_argument("--numbers", type=str, default="125,148,189,215,244,299,318,365,412,520,610,740,850,910,1140,1320,1780,2350,3100,4800")
    parser.add_argument("--lat", type=float, default=float(grid["defaults"]["lat"]))
    parser.add_argument("--lon", type=float, default=float(grid["defaults"]["lon"]))
    parser.add_argument("--utc", type=str, default="2026-06-21T16:00:00Z")
    parser.add_argument("--date", type=str, default="2026-12-01")
    args = parser.parse_args(argv)

    if args.op == "enf_correlate":
        ref, clip = make_synthetic_enf_demo(grid)
        out = correlate_enf_series(ref, clip, grid)
    elif args.op == "benford":
        vals = [float(x.strip()) for x in args.numbers.split(",") if x.strip()]
        out = benford_audit(vals, grid)
    elif args.op == "solar_shadow":
        out = solar_shadow_geometry(args.lat, args.lon, args.utc, grid)
    else:
        out = weather_corroborate(args.lat, args.lon, args.date, grid)

    print(json.dumps(out, indent=grid["json_indent"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
