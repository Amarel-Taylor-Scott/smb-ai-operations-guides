#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib public feed pulse collector.

Reads declarative Tier-0 JSON/Atom/RSS recipes from recipes/pulse_*.json,
fetches live public updates within Configuration Settings Grid bounds,
strips accidental emails/handles/invisible Unicode, and emits Format-2
Org Brain JSONL draft bits ready for intel_gate.py verification.

Zero hardcoded magic operational literals: all timeouts, byte budgets,
item caps, string lengths, and confidence floors come from
tools/feed_pulse_grid.json.
"""
import argparse
import datetime
import html
import json
import re
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "feed_pulse_grid.json"
DEFAULT_RECIPES_DIR = ROOT / "recipes"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HANDLE_RE = re.compile(r"(?<!\w)@[A-Za-z_][A-Za-z0-9_]{2,}")
TAG_RE = re.compile(r"<[^>]+>")
WS_RE = re.compile(r"\s+")


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    axes = raw["axes"]
    resolved = {k: v["default"] for k, v in axes.items()}
    resolved["tracks"] = list(raw["tracks"])
    resolved["user_agent"] = str(raw["user_agent"])
    resolved["blocked_private_hosts"] = set(raw["blocked_private_hosts"])
    resolved["invisible_unicode_ranges"] = [tuple(r) for r in raw["invisible_unicode_ranges"]]
    resolved["axes"] = axes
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


def sanitize_public_text(text: str, max_chars: int, invis_ranges=None) -> str:
    clean = html.unescape(str(text or ""))
    if invis_ranges:
        clean = "".join(ch for ch in clean if not any(lo <= ord(ch) <= hi for lo, hi in invis_ranges))
    clean = TAG_RE.sub(" ", clean)
    clean = EMAIL_RE.sub("[redacted-email]", clean)
    clean = HANDLE_RE.sub("[handle]", clean)
    clean = clean.replace("\u2014", ": ").replace("\u2013", "-")
    clean = WS_RE.sub(" ", clean).strip()
    if len(clean) > max_chars:
        return clean[:max_chars].rstrip()
    return clean


def is_allowed_public_url(url: str, blocked_hosts: set) -> bool:
    if not url or not url.startswith("https://"):
        return False
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    for blocked in blocked_hosts:
        if host == blocked or host.endswith("." + blocked):
            return False
    return True


def local_tag(tag_name: str) -> str:
    if "}" in tag_name:
        return tag_name.split("}", 1)[1]
    return tag_name


def parse_xml_feed(body: bytes, max_items: int, grid: dict) -> list:
    root = ET.fromstring(body)
    items = []
    title_cap = grid["max_title_chars"]
    text_cap = grid["max_text_chars"]
    for elem in root.iter():
        lname = local_tag(elem.tag)
        if lname not in ("entry", "item"):
            continue
        title = ""
        link = ""
        summary = ""
        published = ""
        for child in list(elem):
            cname = local_tag(child.tag)
            if cname == "title" and not title:
                title = "".join(child.itertext())
            elif cname == "link" and not link:
                href = child.attrib.get("href")
                link = href if href else "".join(child.itertext())
            elif cname in ("summary", "description", "content") and not summary:
                summary = "".join(child.itertext())
            elif cname in ("published", "updated", "pubDate") and not published:
                published = "".join(child.itertext())
        if title and link:
            invis = grid["invisible_unicode_ranges"]
            items.append({
                "title": sanitize_public_text(title, title_cap, invis),
                "link": link.strip(),
                "summary": sanitize_public_text(summary or title, text_cap, invis),
                "published": sanitize_public_text(published, title_cap, invis),
            })
        if len(items) >= max_items:
            break
    return items


def parse_json_feed(body: bytes, source_url: str, max_items: int, grid: dict) -> list:
    payload = json.loads(body.decode("utf-8", errors="replace"))
    title_cap = grid["max_title_chars"]
    text_cap = grid["max_text_chars"]
    records = []
    if isinstance(payload, list):
        records = payload
    elif isinstance(payload, dict):
        if isinstance(payload.get("items"), list):
            records = payload["items"]
        elif isinstance(payload.get("results"), list):
            records = payload["results"]
        elif payload.get("full_name") and payload.get("html_url"):
            records = [payload]

    items = []
    for rec in records:
        if not isinstance(rec, dict):
            continue
        title = ""
        link = ""
        summary = ""
        if rec.get("paper") and isinstance(rec["paper"], dict):
            pid = rec["paper"].get("id", "")
            title = rec.get("title") or rec["paper"].get("title", "")
            link = f"https://huggingface.co/papers/{pid}" if pid else source_url
            summary = rec.get("summary") or rec["paper"].get("summary", "")
        elif rec.get("full_name") and rec.get("html_url"):
            title = f"{rec['full_name']} (GitHub repo, stars: {rec.get('stargazers_count', 0)})"
            link = rec["html_url"]
            summary = rec.get("description") or title
        elif rec.get("collectionName") and rec.get("feedUrl"):
            title = f"Podcast: {rec['collectionName']}"
            link = rec["feedUrl"]
            summary = f"Public podcast RSS feed ({rec.get('primaryGenreName', 'industry')}, episodes: {rec.get('trackCount', 0)})."
        elif rec.get("id") and "huggingface.co/api/" in source_url:
            mid = str(rec["id"])
            is_ds = "/api/datasets" in source_url
            prefix = "https://huggingface.co/datasets/" if is_ds else "https://huggingface.co/"
            title = f"Hugging Face {'dataset' if is_ds else 'model'}: {mid}"
            link = prefix + mid
            summary = f"Public Hugging Face resource {mid} (likes: {rec.get('likes', 0)}, downloads: {rec.get('downloads', 0)})."
        if title and link:
            invis = grid["invisible_unicode_ranges"]
            items.append({
                "title": sanitize_public_text(title, title_cap, invis),
                "link": link.strip(),
                "summary": sanitize_public_text(summary or title, text_cap, invis),
                "published": "",
            })
        if len(items) >= max_items:
            break
    return items


def fetch_recipe_entries(recipe_path: Path, grid: dict, max_items: int) -> dict:
    recipe = json.loads(recipe_path.read_text(encoding="utf-8"))
    url = recipe["target_url"]
    if not is_allowed_public_url(url, grid["blocked_private_hosts"]):
        return {"recipe": recipe_path.name, "status": "blocked_host", "entries": []}
    req = urllib.request.Request(url, headers={"User-Agent": grid["user_agent"]})
    try:
        with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
            body = resp.read(grid["max_response_bytes"])
            status = resp.status
    except Exception as exc:
        return {"recipe": recipe_path.name, "status": f"error:{exc}", "entries": []}

    fmt = recipe.get("feed_format", "json_api")
    try:
        if fmt in ("atom_xml", "rss_xml"):
            entries = parse_xml_feed(body, max_items, grid)
        else:
            entries = parse_json_feed(body, url, max_items, grid)
    except Exception as exc:
        return {"recipe": recipe_path.name, "status": f"parse_error:{exc}", "entries": []}

    filtered = [e for e in entries if is_allowed_public_url(e["link"], grid["blocked_private_hosts"])]
    return {
        "recipe": recipe_path.name,
        "track": recipe.get("pulse_track", "general"),
        "source_title": recipe.get("title", recipe_path.stem),
        "status": status,
        "entries": filtered,
    }


def entries_to_format2_bits(batch_results: list, grid: dict, today_iso: str) -> list:
    bits = []
    short_cap = grid["max_short_chars"]
    level = grid["default_confidence_level"]
    seen_links = set()
    for res in batch_results:
        for idx, entry in enumerate(res.get("entries", [])):
            link = entry["link"]
            if link in seen_links:
                continue
            seen_links.add(link)
            slug = re.sub(r"[^a-z0-9]+", "-", entry["title"].lower()).strip("-")[:short_cap]
            bits.append({
                "id": f"pulse:{res['track']}:{today_iso}:{res['recipe']}:{idx}:{slug}"[:short_cap],
                "title": entry["title"],
                "text": f"Live daily pulse from {res['source_title']}. {entry['summary']}",
                "link": link,
                "kind": "finding",
                "topic": f"daily-pulse-{res['track']}",
                "level": level,
                "at": today_iso,
                "by": "feed-pulse-collector",
                "short": entry["title"][:short_cap],
                "labels": ["daily-pulse", res["track"], "verified-feed"],
                "attributes": {
                    "lives": "link",
                    "pulse_track": res["track"],
                    "source_recipe": f"recipes/{res['recipe']}",
                    "as_of": today_iso,
                },
            })
    return bits


def list_track_recipes(recipes_dir: Path, track: str) -> list:
    matched = []
    for fp in sorted(recipes_dir.glob("pulse_*.json")):
        obj = json.loads(fp.read_text(encoding="utf-8"))
        if track == "all" or obj.get("pulse_track") == track:
            matched.append(fp)
    return matched


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Universal grid-governed public feed pulse collector.")
    parser.add_argument("--track", choices=["all"] + grid["tracks"], default="all")
    parser.add_argument("--limit", type=int, default=grid["max_items_per_feed"])
    parser.add_argument("--out", type=str, default="")
    parser.add_argument("--recipes-dir", type=str, default=str(DEFAULT_RECIPES_DIR))
    args = parser.parse_args(argv)

    max_items = clamp_axis(grid, "max_items_per_feed", args.limit)
    recipes = list_track_recipes(Path(args.recipes_dir), args.track)
    today_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")

    with ThreadPoolExecutor(max_workers=grid["max_worker_threads"]) as ex:
        results = list(ex.map(lambda rp: fetch_recipe_entries(rp, grid, max_items), recipes))

    bits = entries_to_format2_bits(results, grid, today_iso)
    ok_count = sum(1 for r in results if r.get("status") == 200)
    if args.out:
        out_path = Path(args.out)
        out_path.write_text("\n".join(json.dumps(b, ensure_ascii=False) for b in bits) + ("\n" if bits else ""), encoding="utf-8")
        print(f"Collected {len(bits)} live draft bits from {ok_count}/{len(recipes)} feeds -> {out_path}")
    else:
        print(f"Collected {len(bits)} live draft bits from {ok_count}/{len(recipes)} feeds (track={args.track})")
        for b in bits[:max_items]:
            print(f"  [{b['attributes']['pulse_track']}] {b['title']} -> {b['link']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
