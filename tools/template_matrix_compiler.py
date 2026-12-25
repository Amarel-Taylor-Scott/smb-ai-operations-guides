#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib scenario template matrix compiler.

Compiles 1,086 distinct, domain-grounded, copy-paste AI assistant prompt blueprints
by combining verified declarative catalogs (40 trades, 21 SMB verticals, 17 functional
units / vertical systems, and 8 entity archetypes) with Configuration Settings Grid
scenario dimensions in tools/template_matrix_grid.json.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "template_matrix_grid.json"
DEFAULT_OUT_PATH = ROOT / "data/grok_bot_template_library_1086.jsonl"
WS_RE = re.compile(r"\s+")


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["invisible_unicode_ranges"] = [tuple(r) for r in raw["invisible_unicode_ranges"]]
    for key in ("trade_scenarios", "vertical_scenarios", "unit_scenarios", "entity_scenarios"):
        resolved[key] = list(raw[key])
    return resolved


def sanitize_line(text: str, max_chars: int, invis_ranges: list) -> str:
    clean = str(text or "")
    clean = "".join(ch for ch in clean if not any(lo <= ord(ch) <= hi for lo, hi in invis_ranges))
    clean = clean.replace("\u2014", ": ").replace("\u2013", "-")
    clean = WS_RE.sub(" ", clean).strip()
    if len(clean) > max_chars:
        return clean[:max_chars].rstrip()
    return clean


def load_jsonl(path: Path) -> list:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def compile_matrix(root: Path, grid: dict) -> list:
    invis = grid["invisible_unicode_ranges"]
    tcap = grid["max_title_chars"]
    scap = grid["max_short_chars"]
    pcap = grid["max_prompt_chars"]
    setup_min = grid["default_setup_minutes"]
    blueprints = []

    # 1. 40 Blue-Collar & Esoteric Trades x 15 Scenarios = 600 blueprints
    trades = load_jsonl(root / "data/bluecollar_trades_catalog_40.jsonl")
    for tr in trades:
        for sc in grid["trade_scenarios"]:
            bid = f"tpl:trade:{tr['trade_id']}:{sc['code']}"
            title = sanitize_line(f"Grok Bot Template ({tr['name']}): {sc['name']}", tcap, invis)
            short = sanitize_line(f"{tr['name']} ({tr['typical_ticket_usd']}): {sc['action']}", scap, invis)
            prompt = sanitize_line(
                f"ROLE: Draft-first AI operations assistant for [COMPANY NAME], a {tr['name']} shop ({tr['typical_ticket_usd']}). "
                f"MISSION: {sc['action']}. "
                f"DOMAIN CONTEXT: Recurring hook = {tr['recurring_hook']}; $0 lead sources = {tr['free_lead_source']}; top workflow = {tr['top_ai_replacement']}. "
                f"GUARDRAILS: Never invent prices, licences, or arrival times; output draft-only for owner 1-click sign-off; match English or Spanish.",
                pcap, invis,
            )
            blueprints.append({
                "id": bid,
                "layer": "trade",
                "domain_id": tr["trade_id"],
                "domain_name": tr["name"],
                "scenario_code": sc["code"],
                "title": title,
                "short": short,
                "setup_minutes": setup_min,
                "base_template": sc["base_template"],
                "guide": tr["guide"],
                "prompt_blueprint": prompt,
            })

    # 2. 21 SMB Verticals x 12 Scenarios = 252 blueprints
    verticals = load_jsonl(root / "data/smb_verticals_21_catalog.jsonl")
    for vt in verticals:
        for sc in grid["vertical_scenarios"]:
            bid = f"tpl:vertical:{vt['vertical_id']}:{sc['code']}"
            title = sanitize_line(f"Grok Bot Template ({vt['name']}): {sc['name']}", tcap, invis)
            short = sanitize_line(f"{vt['name']} ({vt['typical_ticket']}): {sc['action']}", scap, invis)
            prompt = sanitize_line(
                f"ROLE: Draft-first AI operations assistant for [COMPANY NAME] in {vt['name']} ({vt['typical_ticket']}). "
                f"MISSION: {sc['action']}. "
                f"VERTICAL CONTEXT: Recurring lever = {vt['recurring_hook']}; organic acquisition = {vt['lead_channel']}. "
                f"GUARDRAILS: Zero fabricated policies, zero personal PII scraping, draft-only approval before external send.",
                pcap, invis,
            )
            blueprints.append({
                "id": bid,
                "layer": "vertical",
                "domain_id": vt["vertical_id"],
                "domain_name": vt["name"],
                "scenario_code": sc["code"],
                "title": title,
                "short": short,
                "setup_minutes": setup_min,
                "base_template": sc["base_template"],
                "guide": vt["guide"],
                "prompt_blueprint": prompt,
            })

    # 3. 17 Corporate Functional Units & Vertical System Tracks x 10 Scenarios = 170 blueprints
    systems = load_jsonl(root / "data/github_business_systems_56.jsonl")
    units = {}
    for s in systems:
        u = s["unit"]
        units.setdefault(u, {"unit": u, "label": s["unit_label"], "repos": []})["repos"].append(s["repo"])
    for ukey in sorted(units.keys()):
        uinfo = units[ukey]
        repo_list = ", ".join(uinfo["repos"])
        for sc in grid["unit_scenarios"]:
            bid = f"tpl:unit:{ukey}:{sc['code']}"
            title = sanitize_line(f"Grok Bot Template ({uinfo['label']}): {sc['name']}", tcap, invis)
            short = sanitize_line(f"{uinfo['label']} ({repo_list[:48]}): {sc['action']}", scap, invis)
            prompt = sanitize_line(
                f"ROLE: Department AI systems lead for {uinfo['label']} at [COMPANY NAME]. "
                f"MISSION: {sc['action']}. "
                f"VERIFIED OPEN-SOURCE GITHUB SYSTEMS: {repo_list}. "
                f"GUARDRAILS: Cite exact repository licences (MIT/Apache vs AGPL), keep human sign-off on financial/legal writes, never leak private secrets.",
                pcap, invis,
            )
            blueprints.append({
                "id": bid,
                "layer": "functional_unit",
                "domain_id": ukey,
                "domain_name": uinfo["label"],
                "scenario_code": sc["code"],
                "title": title,
                "short": short,
                "setup_minutes": setup_min,
                "base_template": sc["base_template"],
                "guide": "guides/systems/functional-unit-manual-ops-to-github-ai-agent-matrix.md",
                "prompt_blueprint": prompt,
            })

    # 4. 8 Entity Archetypes x 8 Executive Scenarios = 64 blueprints
    entities = load_jsonl(root / "data/entity_archetype_stacks_8.jsonl")
    for ent in entities:
        stack_str = ", ".join(ent["recommended_github_stack"])
        for sc in grid["entity_scenarios"]:
            bid = f"tpl:entity:{ent['archetype_id']}:{sc['code']}"
            title = sanitize_line(f"Grok Bot Template ({ent['entity_type']}): {sc['name']}", tcap, invis)
            short = sanitize_line(f"{ent['archetype_id']} ({ent['annual_revenue_band']}): {sc['action']}", scap, invis)
            prompt = sanitize_line(
                f"ROLE: Executive systems & AI operations advisor for {ent['entity_type']} ({ent['annual_revenue_band']}). "
                f"MISSION: {sc['action']}. "
                f"REFERENCE STACK: {stack_str} (est. infra: {ent['estimated_monthly_infra_usd']}). "
                f"GUARDRAILS: Respect build-vs-buy TCO break-evens, enforce strict public-vs-private Org Brain separation, cite official sources only.",
                pcap, invis,
            )
            blueprints.append({
                "id": bid,
                "layer": "entity_archetype",
                "domain_id": ent["archetype_id"],
                "domain_name": ent["entity_type"],
                "scenario_code": sc["code"],
                "title": title,
                "short": short,
                "setup_minutes": setup_min,
                "base_template": sc["base_template"],
                "guide": "guides/systems/entity-archetype-software-stack-blueprints.md",
                "prompt_blueprint": prompt,
            })

    return blueprints


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Compile or search the 1,086-blueprint Grok Bot template matrix.")
    parser.add_argument("--out", type=str, default=str(DEFAULT_OUT_PATH))
    parser.add_argument("--search", type=str, default="")
    parser.add_argument("--limit", type=int, default=grid["default_setup_minutes"])
    args = parser.parse_args(argv)

    rows = compile_matrix(ROOT, grid)
    if args.search:
        needle = args.search.lower()
        hits = [r for r in rows if needle in (r["title"] + " " + r["prompt_blueprint"]).lower()]
        print(f"Found {len(hits)} matching Grok Bot templates for {args.search!r}:")
        for h in hits[:args.limit]:
            print(f"  [{h['id']}] {h['title']} (base: {h['base_template']})")
        return 0

    out_path = Path(args.out)
    out_path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(f"Compiled {len(rows)} unique domain-grounded Grok Bot templates -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
