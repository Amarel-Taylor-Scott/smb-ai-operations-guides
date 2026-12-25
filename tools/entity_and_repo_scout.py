#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib public entity & GitHub repository scout.

Queries zero-key public registries (GLEIF LEI, ProPublica IRS 990 nonprofits,
FDIC active banks, Launch HN startups, and GitHub repository search) within
Configuration Settings Grid bounds, strips accidental emails/handles/invisible
Unicode, and emits Format-2 Org Brain JSONL drafts.
"""
import argparse
import datetime
import html
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "entity_scout_grid.json"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
HANDLE_RE = re.compile(r"(?<!\w)@[A-Za-z_][A-Za-z0-9_]{2,}")
WS_RE = re.compile(r"\s+")


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["modes"] = list(raw["modes"])
    resolved["endpoints"] = dict(raw["endpoints"])
    resolved["user_agent"] = str(raw["user_agent"])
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
    clean = EMAIL_RE.sub("[redacted-email]", clean)
    clean = HANDLE_RE.sub("[handle]", clean)
    clean = clean.replace("\u2014", ": ").replace("\u2013", "-")
    clean = WS_RE.sub(" ", clean).strip()
    if len(clean) > max_chars:
        return clean[:max_chars].rstrip()
    return clean


def build_url(grid: dict, mode: str, query: str, limit: int) -> str:
    template = grid["endpoints"][mode]
    return template.format(query=urllib.parse.quote(query or ""), limit=limit)


def parse_records(mode: str, payload: dict, grid: dict, limit: int, today_iso: str) -> list:
    invis = grid["invisible_unicode_ranges"]
    tcap = grid["max_title_chars"]
    bcap = grid["max_text_chars"]
    scap = grid["max_short_chars"]
    lvl = grid["default_confidence_level"]
    out = []

    if mode == "gleif":
        for rec in (payload.get("data") or [])[:limit]:
            lei = rec.get("id", "")
            ent = (rec.get("attributes") or {}).get("entity") or {}
            name = (ent.get("legalName") or {}).get("name", lei)
            jur = ent.get("jurisdiction", "unknown")
            st = ent.get("status", "unknown")
            link = f"https://search.gleif.org/#/record/{lei}"
            title = sanitize_text(f"GLEIF LEI Entity: {name} ({jur})", tcap, invis)
            body = sanitize_text(f"Public GLEIF Global Legal Entity Identifier record {lei} for {name}. Jurisdiction: {jur}. Status: {st}.", bcap, invis)
            out.append({"id": f"entity:gleif:{lei}", "title": title, "text": body, "link": link, "kind": "entity", "topic": "public-entity-registry", "level": lvl, "at": today_iso, "by": "entity-repo-scout", "short": title[:scap], "labels": ["entity", "gleif", "lei"], "attributes": {"lives": "link", "lei": lei, "jurisdiction": jur, "as_of": today_iso}})

    elif mode == "nonprofit":
        for org in (payload.get("organizations") or [])[:limit]:
            ein = str(org.get("ein", ""))
            name = org.get("name", ein)
            loc = f"{org.get('city', '')}, {org.get('state', '')}".strip(", ")
            link = f"https://projects.propublica.org/nonprofits/organizations/{ein}"
            title = sanitize_text(f"IRS 990 Nonprofit Entity: {name} (EIN {ein})", tcap, invis)
            body = sanitize_text(f"Public ProPublica Nonprofit Explorer IRS 990 record for {name} (EIN {ein}, {loc}).", bcap, invis)
            out.append({"id": f"entity:irs990:{ein}", "title": title, "text": body, "link": link, "kind": "entity", "topic": "public-nonprofit-registry", "level": lvl, "at": today_iso, "by": "entity-repo-scout", "short": title[:scap], "labels": ["entity", "nonprofit", "irs-990"], "attributes": {"lives": "link", "ein": ein, "as_of": today_iso}})

    elif mode == "fdic":
        for row in (payload.get("data") or [])[:limit]:
            d = row.get("data") or {}
            cert = str(d.get("CERT", ""))
            name = d.get("NAME", cert)
            st = d.get("STALP", "")
            city = d.get("CITY", "")
            link = "https://banks.data.fdic.gov/bankfind-suite/bankfind"
            title = sanitize_text(f"FDIC Active Bank: {name} ({city}, {st})", tcap, invis)
            body = sanitize_text(f"Active US FDIC-insured financial institution {name} (Cert {cert}, {city}, {st}).", bcap, invis)
            out.append({"id": f"entity:fdic:{cert}", "title": title, "text": body, "link": link, "kind": "entity", "topic": "public-bank-registry", "level": lvl, "at": today_iso, "by": "entity-repo-scout", "short": title[:scap], "labels": ["entity", "fdic", "bank"], "attributes": {"lives": "link", "fdic_cert": cert, "as_of": today_iso}})

    elif mode == "launch_hn":
        for hit in (payload.get("hits") or [])[:limit]:
            oid = str(hit.get("objectID", ""))
            htitle = hit.get("title", "")
            link = hit.get("url") or f"https://news.ycombinator.com/item?id={oid}"
            title = sanitize_text(htitle, tcap, invis)
            body = sanitize_text(f"Public Launch HN startup submission ({hit.get('points', 0)} points, {str(hit.get('created_at', ''))[:10]}): {htitle}.", bcap, invis)
            out.append({"id": f"startup:hn:{oid}", "title": title, "text": body, "link": link, "kind": "finding", "topic": "startup-launches", "level": lvl, "at": today_iso, "by": "entity-repo-scout", "short": title[:scap], "labels": ["startup", "launch-hn", "saas"], "attributes": {"lives": "link", "as_of": today_iso}})

    elif mode == "github_topic":
        for repo in (payload.get("items") or [])[:limit]:
            full = repo.get("full_name", "")
            link = repo.get("html_url", "")
            stars = repo.get("stargazers_count", 0)
            lic = (repo.get("license") or {}).get("spdx_id") or "unspecified"
            desc = repo.get("description") or full
            title = sanitize_text(f"GitHub System: {full} ({stars} stars, {lic})", tcap, invis)
            body = sanitize_text(f"Open-source GitHub repository {full} ({stars} stars, licence: {lic}, language: {repo.get('language') or 'Multi'}): {desc}", bcap, invis)
            slug = re.sub(r"[^a-z0-9/_-]+", "", full.lower())
            out.append({"id": f"github:{slug}", "title": title, "text": body, "link": link, "kind": "tool", "topic": "open-source-business-systems", "level": lvl, "at": today_iso, "by": "entity-repo-scout", "short": title[:scap], "labels": ["github", "open-source", "business-system"], "attributes": {"lives": "link", "licence": lic, "stars": stars, "as_of": today_iso}})

    return out


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Universal grid-governed public entity & GitHub system scout.")
    parser.add_argument("--mode", choices=grid["modes"], required=True)
    parser.add_argument("--query", type=str, default="")
    parser.add_argument("--limit", type=int, default=grid["max_results"])
    parser.add_argument("--out", type=str, default="")
    args = parser.parse_args(argv)

    limit = clamp_axis(grid, "max_results", args.limit)
    url = build_url(grid, args.mode, args.query, limit)
    req = urllib.request.Request(url, headers={"User-Agent": grid["user_agent"], "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=grid["request_timeout_seconds"]) as resp:
        raw = resp.read(grid["max_response_bytes"])
    payload = json.loads(raw.decode("utf-8", errors="replace"))
    today_iso = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    records = parse_records(args.mode, payload, grid, limit, today_iso)

    if args.out:
        Path(args.out).write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in records) + ("\n" if records else ""), encoding="utf-8")
        print(f"Scouted {len(records)} public records ({args.mode}) -> {args.out}")
    else:
        print(f"Scouted {len(records)} public records ({args.mode}):")
        for r in records:
            print(f"  {r['title']} -> {r['link']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
