import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCOUT = ROOT / "tools/entity_and_repo_scout.py"
GRID = ROOT / "tools/entity_scout_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0, 10}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_entity_scout_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(SCOUT.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {SCOUT.name}: {violations}"


def test_entity_scout_domain_agnostic_naming_gate():
    tree = ast.parse(SCOUT.read_text(encoding="utf-8"))
    names = [SCOUT.stem.lower(), GRID.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_entity_scout_parsers_and_sanitizer():
    sys.path.insert(0, str(ROOT / "tools"))
    import entity_and_repo_scout as mod

    grid = mod.load_grid(GRID)
    assert grid["max_short_chars"] <= grid["max_title_chars"] < grid["max_text_chars"]
    zwsp = chr(0x200B)
    emdash = chr(0x2014)
    clean = mod.sanitize_text(f"Email a@b.com @user {zwsp}{emdash} ok", grid["max_text_chars"], grid["invisible_unicode_ranges"])
    assert "@" not in clean and zwsp not in clean and emdash not in clean

    gleif_sample = {"data": [{"id": "549300SAMPLELEI00001", "attributes": {"entity": {"legalName": {"name": "Example Corp"}, "jurisdiction": "US-DE", "status": "ACTIVE"}}}]}
    parsed = mod.parse_records("gleif", gleif_sample, grid, 3, "2026-12-25")
    assert len(parsed) == 1 and parsed[0]["attributes"]["lei"] == "549300SAMPLELEI00001"
