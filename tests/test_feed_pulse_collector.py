import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTOR = ROOT / "tools/feed_pulse_collector.py"
GRID = ROOT / "tools/feed_pulse_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0, 200}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_collector_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(COLLECTOR.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {COLLECTOR.name}: {violations}"


def test_collector_domain_agnostic_naming_gate():
    tree = ast.parse(COLLECTOR.read_text(encoding="utf-8"))
    names = [COLLECTOR.stem.lower(), GRID.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_collector_grid_and_parsers_unit():
    import sys
    sys.path.insert(0, str(ROOT / "tools"))
    import feed_pulse_collector as mod

    grid = mod.load_grid(GRID)
    assert grid["max_short_chars"] <= grid["max_title_chars"] < grid["max_text_chars"]
    assert mod.is_allowed_public_url("https://huggingface.co/api/daily_papers", grid["blocked_private_hosts"])
    assert not mod.is_allowed_public_url("https://www.facebook.com/groups/example", grid["blocked_private_hosts"])
    assert not mod.is_allowed_public_url("https://x.com/someone", grid["blocked_private_hosts"])

    sanitized = mod.sanitize_public_text("Contact test@example.com or @userhandle \u200b\u2014 hello", grid["max_text_chars"], grid["invisible_unicode_ranges"])
    assert "@" not in sanitized and "\u2014" not in sanitized and "\u200b" not in sanitized

    xml_sample = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><entry><title>Chronos v2.0</title><link href="https://github.com/amazon-science/chronos-forecasting/releases/tag/v2.0"/><summary>Fast CPU update.</summary></entry></feed>"""
    parsed = mod.parse_xml_feed(xml_sample, 2, grid)
    assert len(parsed) == 1 and parsed[0]["title"] == "Chronos v2.0"
