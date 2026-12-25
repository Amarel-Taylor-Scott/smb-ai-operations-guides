import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WB = ROOT / "tools/dork_and_operator_workbench.py"
GRID = ROOT / "tools/dork_operator_grid.json"
CAT = ROOT / "data/lawful_search_operators_and_dorks_64.jsonl"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_dork_workbench_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(WB.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {WB.name}: {violations}"


def test_dork_workbench_domain_agnostic_naming_gate():
    tree = ast.parse(WB.read_text(encoding="utf-8"))
    names = [WB.stem.lower(), GRID.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_all_64_dorks_lawful_and_safety_guardrail_blocks_offensive_queries():
    sys.path.insert(0, str(ROOT / "tools"))
    import dork_and_operator_workbench as mod

    grid = mod.load_grid(GRID)
    rows = mod.load_recipes(CAT)
    assert len(rows) == 64
    for r in rows:
        assert mod.is_lawful_query(r["query_template"], grid), f"Unsafe recipe {r['id']}"
    assert not mod.is_lawful_query("inurl:wp-config password", grid)
    rendered = mod.render_template('site:.gov filetype:pdf "{TOPIC}"', {"TOPIC": "septic"}, grid)
    assert '"septic"' in rendered
