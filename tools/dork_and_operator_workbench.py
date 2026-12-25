#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib lawful search-operator & dork workbench.

Compiles parameterized public discovery queries across 8 search grammars
(web dorks, GitHub code/repo search, Wayback CDX, Socrata SoQL, CKAN,
OpenAlex/arXiv, indie/multilingual search, and authorized self-domain
defensive hygiene checks) while enforcing strict fail-closed anti-abuse
guardrails from config/dork_operator_grid.json.
"""
import argparse
import json
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def default_grid_path() -> Path:
    cand = ROOT / "config/dork_operator_grid.json"
    if cand.is_file():
        return cand
    return HERE / "dork_operator_grid.json"


def default_catalog_path() -> Path:
    cand = ROOT / "catalog/lawful_dorks.jsonl"
    if cand.is_file():
        return cand
    return ROOT / "data/lawful_search_operators_and_dorks_64.jsonl"


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["grammars"] = list(raw["grammars"])
    resolved["forbidden_offensive_tokens"] = [t.lower() for t in raw["forbidden_offensive_tokens"]]
    resolved["web_engines"] = dict(raw["web_engines"])
    return resolved


def is_lawful_query(query_text: str, grid: dict) -> bool:
    low = str(query_text or "").lower()
    for bad in grid["forbidden_offensive_tokens"]:
        if bad in low:
            return False
    return True


def render_template(template: str, params: dict, grid: dict) -> str:
    rendered = str(template)
    for k, v in params.items():
        rendered = rendered.replace("{" + k.upper() + "}", str(v))
    if not is_lawful_query(rendered, grid):
        raise ValueError("Blocked by lawful search safety guardrail")
    cap = grid["max_query_chars"]
    if len(rendered) > cap:
        return rendered[:cap]
    return rendered


def build_clickable_url(grammar: str, query_text: str, grid: dict) -> str:
    if query_text.startswith("https://"):
        return query_text
    enc = urllib.parse.quote(query_text)
    if grammar == "github_code_search":
        return grid["web_engines"]["github_human_browser"].format(q=enc)
    return grid["web_engines"]["duckduckgo"].format(q=enc)


def load_recipes(path: Path) -> list:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def main(argv=None) -> int:
    grid = load_grid(default_grid_path())
    parser = argparse.ArgumentParser(description="Lawful search-operator, dork & multi-grammar query workbench.")
    parser.add_argument("--grammar", choices=["all"] + grid["grammars"], default="all")
    parser.add_argument("--topic", type=str, default="HVAC")
    parser.add_argument("--city", type=str, default="Austin")
    parser.add_argument("--state", type=str, default="Texas")
    parser.add_argument("--domain", type=str, default="example.com")
    parser.add_argument("--limit", type=int, default=grid["max_results_preview"])
    args = parser.parse_args(argv)

    recipes = load_recipes(default_catalog_path())
    if args.grammar != "all":
        recipes = [r for r in recipes if r["grammar"] == args.grammar]

    params = {
        "TOPIC": args.topic,
        "TRADE": args.topic,
        "TASK": args.topic,
        "INDUSTRY": args.topic,
        "INDUSTRY_OR_NICHE": args.topic,
        "INDUSTRY_KEYWORDS": args.topic,
        "CATEGORY_OR_VENDOR": args.topic,
        "VENDOR": args.topic,
        "VENDOR_OR_CATEGORY": args.topic,
        "VENDOR_OR_TOOL": args.topic,
        "INCUMBENT": args.topic,
        "CITY": args.city,
        "COUNTY": args.city,
        "CITY_OR_STATE": args.state,
        "STATE": args.state,
        "DOMAIN": args.domain,
        "YOUR_OWN_DOMAIN": args.domain,
        "YOUR_COMPANY_NAME": args.topic,
    }
    print(f"Rendered {min(len(recipes), args.limit)} / {len(recipes)} lawful operator queries (grammar={args.grammar}):")
    for r in recipes[:args.limit]:
        q = render_template(r["query_template"], params, grid)
        url = build_clickable_url(r["grammar"], q, grid)
        print(f"  [{r['id']}] ({r['grammar']}) {r['title']}")
        print(f"    QUERY: {q}")
        print(f"    LINK : {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
