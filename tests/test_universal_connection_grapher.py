import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "tools/universal_connection_grapher.py"
GRID_PATH = ROOT / "tools/connection_graph_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_connection_grapher_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {MOD_PATH.name}: {violations}"


def test_connection_grapher_domain_agnostic_naming_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    names = [MOD_PATH.stem.lower(), GRID_PATH.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_connection_grapher_codegraph_docgraph_and_cross_edges(tmp_path):
    sys.path.insert(0, str(ROOT / "tools"))
    import universal_connection_grapher as mod

    grid = mod.load_grid(GRID_PATH)
    (tmp_path / "alpha.py").write_text("def compute_signal():\n    return 1\n", encoding="utf-8")
    (tmp_path / "beta.py").write_text("import alpha\ndef run():\n    return alpha.compute_signal()\n", encoding="utf-8")
    (tmp_path / "guide.md").write_text("# Guide\nSee `beta.py` and [notes](notes.md) for telemetry verification graphs.\n", encoding="utf-8")
    (tmp_path / "notes.md").write_text("# Notes\nTelemetry verification graphs connect code modules cleanly.\n", encoding="utf-8")

    g = mod.build_graph(tmp_path, "mixed", grid)
    assert g["nodes_count"] == 4
    assert g["edges_count"] >= 3
    rels = {e["relation"] for e in g["edges_sample"]}
    assert "imports" in rels and "references" in rels
    mmd = mod.render_mermaid(g, grid)
    assert "flowchart LR" in mmd
