import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPILER = ROOT / "tools/template_matrix_compiler.py"
GRID = ROOT / "tools/template_matrix_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0, 48}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_template_compiler_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(COMPILER.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {COMPILER.name}: {violations}"


def test_template_compiler_domain_agnostic_naming_gate():
    tree = ast.parse(COMPILER.read_text(encoding="utf-8"))
    names = [COMPILER.stem.lower(), GRID.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_template_compiler_produces_1086_unique_blueprints():
    sys.path.insert(0, str(ROOT / "tools"))
    import template_matrix_compiler as mod

    grid = mod.load_grid(GRID)
    rows = mod.compile_matrix(ROOT, grid)
    assert len(rows) == 1086, f"expected 1086 compiled blueprints, got {len(rows)}"
    ids = {r["id"] for r in rows}
    assert len(ids) == len(rows), "duplicate template IDs found"
    for r in rows[:25]:
        assert (ROOT / r["base_template"]).is_file(), f"missing base template {r['base_template']}"
        assert (ROOT / r["guide"]).is_file(), f"missing guide {r['guide']}"
