#!/usr/bin/env python3
"""Polyglot, Multi-Locale & Alternative Search Engine Diversity Swarm (pure stdlib).

Breaks mono-lingual and single-engine echo chambers by fanning queries across 123
verified global search engines, digital archives, 17-language encyclopedias, national
CKAN/Socrata open-data portals, legal/entity APIs, and indie search engines, then
scoring context diversity via normalized Shannon entropy across category, locale,
and language dimensions.
"""
import argparse
import collections
import datetime
import html
import json
import math
import random
import re
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HANDLE_RE = re.compile(r"(?<!\w)@[A-Za-z_][A-Za-z0-9_]{2,}")
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def default_grid_path() -> Path:
    cand = ROOT / "config/diversity_swarm_grid.json"
    if cand.is_file():
        return cand
    return HERE / "diversity_swarm_grid.json"


def default_catalog_path() -> Path:
    cand = ROOT / "catalog/search_systems.jsonl"
    if cand.is_file():
        return cand
    return ROOT / "data/global_search_engines_and_archives.jsonl"


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["modes"] = list(raw["modes"])
    resolved["archive_categories"] = set(raw["archive_categories"])
    resolved["user_agent"] = str(raw["user_agent"])
    resolved["blocked_private_hosts"] = set(raw["blocked_private_hosts"])
    resolved["invisible_unicode_ranges"] = [tuple(r) for r in raw["invisible_unicode_ranges"]]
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


def sanitize_text(text: str, max_chars: int, invis_ranges: list) -> str:
    clean = html.unescape(str(text or ""))
    clean = "".join(ch for ch in clean if not any(lo <= ord(ch) <= hi for lo, hi in invis_ranges))
    clean = TAG_RE.sub(" ", clean)
    clean = EMAIL_RE.sub("[redacted-email]", clean)
    clean = HANDLE_RE.sub("[handle]", clean)
    clean = clean.replace("\u2014", ": ").replace("\u2013", "-")
    clean = WS_RE.sub(" ", clean).strip()
    if len(clean) > max_chars:
        return clean[:max_chars].rstrip()
    return clean


def shannon_entropy_normalized(values: list) -> float:
    total = len(values)
    if total <= 1:
        return 0.0
    counts = collections.Counter(values)
    unique = len(counts)
    if unique <= 1:
        return 0.0
    entropy = 0.0
    for cnt in counts.values():
        prob = cnt / total
        entropy -= prob * math.log(prob)
    return round(entropy / math.log(unique), 4)


def compute_diversity_report(selected: list) -> dict:
    cats = [e.get("category", "unknown") for e in selected]
    locs = [e.get("locale", "unknown") for e in selected]
    langs = [e.get("language", "unknown") for e in selected]
    return {
        "engines_selected": len(selected),
        "unique_categories": len(set(cats)),
        "unique_locales": len(set(locs)),
        "unique_languages": len(set(langs)),
        "category_entropy_norm": shannon_entropy_normalized(cats),
        "locale_entropy_norm": shannon_entropy_normalized(locs),
        "language_entropy_norm": shannon_entropy_normalized(langs),
    }


def select_engines(catalog: list, mode: str, count: int, seed: int, grid: dict) -> list:
    rng = random.Random(seed)
    pool = list(catalog)
    if mode == "polyglot":
        pool = [e for e in catalog if e.get("language") not in ("en", "multi")] or [e for e in catalog if e.get("language") != "en"] or list(catalog)
        by_lang = {}
        for e in pool:
            by_lang.setdefault(e.get("language", "multi"), []).append(e)
        lang_keys = sorted(by_lang.keys())
        rng.shuffle(lang_keys)
        picked = []
        while len(picked) < count and any(by_lang.values()):
            for lk in lang_keys:
                bucket = by_lang[lk]
                if bucket and len(picked) < count:
                    idx = rng.randrange(len(bucket))
                    picked.append(bucket.pop(idx))
        return picked
    elif mode == "archive_timemachine":
        arch = grid["archive_categories"]
        pool = [e for e in catalog if e.get("category") in arch] or list(catalog)
    elif mode == "balanced_locales":
        by_loc = {}
        for e in catalog:
            by_loc.setdefault(e.get("locale", "global"), []).append(e)
        loc_keys = sorted(by_loc.keys())
        rng.shuffle(loc_keys)
        picked = []
        while len(picked) < count and any(by_loc.values()):
            for lk in loc_keys:
                bucket = by_loc[lk]
                if bucket and len(picked) < count:
                    idx = rng.randrange(len(bucket))
                    picked.append(bucket.pop(idx))
        return picked

    # chaos_serendipity (and stratified fallback): pick across distinct categories first
    by_cat = {}
    for e in pool:
        by_cat.setdefault(e.get("category", "other"), []).append(e)
    cat_keys = sorted(by_cat.keys())
    rng.shuffle(cat_keys)
    picked = []
    while len(picked) < count and any(by_cat.values()):
        for ck in cat_keys:
            bucket = by_cat[ck]
            if bucket and len(picked) < count:
                idx = rng.randrange(len(bucket))
                picked.append(bucket.pop(idx))
    return picked


def substitute_query(probe_url: str, query: str) -> str:
    if not query:
        return probe_url
    parsed = urllib.parse.urlsplit(probe_url)
    params = urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
    if not params:
        return probe_url
    rewritten = []
    changed = False
    for k, v in params:
        if k in ("q", "query", "search", "srsearch", "term", "text", "search_terms", "keywords", "intitle"):
            rewritten.append((k, query))
            changed = True
        else:
            rewritten.append((k, v))
    if not changed:
        return probe_url
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, parsed.path, urllib.parse.urlencode(rewritten), ""))


def probe_engine(engine: dict, query: str, grid: dict) -> dict:
    target = substitute_query(engine["probe_url"], query)
    host = (urllib.parse.urlsplit(target).hostname or "").lower()
    for blocked in grid["blocked_private_hosts"]:
        if host == blocked or host.endswith("." + blocked):
            return {"id": engine["id"], "ok": False, "status": "blocked_host", "url": target}
    req = urllib.request.Request(target, headers={"User-Agent": grid["user_agent"]})
    try:
        with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
            raw = resp.read(grid["max_response_bytes"])
            preview = sanitize_text(raw.decode("utf-8", errors="replace"), grid["max_text_chars"], grid["invisible_unicode_ranges"])
            return {
                "id": engine["id"],
                "title": engine["title"],
                "category": engine["category"],
                "locale": engine["locale"],
                "language": engine["language"],
                "ok": True,
                "status": resp.status,
                "url": target,
                "home_url": engine["home_url"],
                "bytes": len(raw),
                "preview": preview,
            }
    except Exception as exc:
        return {
            "id": engine["id"],
            "title": engine["title"],
            "category": engine["category"],
            "locale": engine["locale"],
            "language": engine["language"],
            "ok": False,
            "status": str(exc),
            "url": target,
            "home_url": engine["home_url"],
            "bytes": 0,
            "preview": "",
        }


def load_catalog(path: Path) -> list:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def main(argv=None) -> int:
    grid = load_grid(default_grid_path())
    parser = argparse.ArgumentParser(description="Polyglot, multi-locale & controlled-chaos alternative search swarm.")
    parser.add_argument("--mode", choices=grid["modes"], default="chaos_serendipity")
    parser.add_argument("--query", type=str, default="energy")
    parser.add_argument("--count", type=int, default=grid["sample_engines_per_run"])
    parser.add_argument("--seed", type=int, default=grid["default_chaos_seed"])
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--out", type=str, default="")
    args = parser.parse_args(argv)

    count = clamp_axis(grid, "sample_engines_per_run", args.count)
    catalog = load_catalog(default_catalog_path())
    selected = select_engines(catalog, args.mode, count, args.seed, grid)
    diversity = compute_diversity_report(selected)

    if args.dry_run:
        print(json.dumps({"mode": args.mode, "query": args.query, "seed": args.seed, "diversity": diversity, "selected": [e["id"] for e in selected]}, indent=2))
        return 0

    with ThreadPoolExecutor(max_workers=grid["max_worker_threads"]) as ex:
        results = list(ex.map(lambda e: probe_engine(e, args.query, grid), selected))

    ok_n = sum(1 for r in results if r["ok"])
    today_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    report = {
        "at_utc": today_iso,
        "mode": args.mode,
        "query": args.query,
        "seed": args.seed,
        "ok_count": ok_n,
        "total_queried": len(results),
        "diversity": diversity,
        "results": results,
    }
    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Swarm complete ({args.mode}, seed={args.seed}): {ok_n}/{len(results)} HTTP 200 | diversity={diversity} -> {args.out}")
    else:
        print(f"Swarm complete ({args.mode}, seed={args.seed}): {ok_n}/{len(results)} HTTP 200 | diversity={diversity}")
        for r in results:
            print(f"  [{'OK' if r['ok'] else 'ERR'}] ({r['locale']}/{r['language']}/{r['category']}) {r['id']}: {r['bytes']} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
