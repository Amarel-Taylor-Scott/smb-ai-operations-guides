import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "tools/archive_semantic_distiller.py"
GRID_PATH = ROOT / "tools/archive_distiller_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_archive_distiller_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {MOD_PATH.name}: {violations}"


def test_archive_distiller_domain_agnostic_naming_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    names = [MOD_PATH.stem.lower(), GRID_PATH.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_archive_distiller_pii_firewall_and_grammar_triples(tmp_path):
    sys.path.insert(0, str(ROOT / "tools"))
    import archive_semantic_distiller as mod

    grid = mod.load_grid(GRID_PATH)
    (tmp_path / "doc_a.md").write_text(
        "# System Overview\nPresidio validates incoming archives. Aleph connects to Neo4j graph stores. "
        "Contact test@example.org or 555-123-4567. OCR (Optical Character Recognition) parses scans.\n",
        encoding="utf-8",
    )
    (tmp_path / "doc_b.md").write_text(
        "# Archive Indexing\nPresidio validates sensitive scans before indexing into graph stores.\n",
        encoding="utf-8",
    )
    (tmp_path / "passwords_vault.txt").write_text("do not index", encoding="utf-8")

    rep = mod.distill_corpus(tmp_path, grid)
    assert rep["documents_distilled"] == 2
    assert rep["restricted_files_skipped"] == 1
    assert rep["pii_redactions"]["emails"] == 1
    assert rep["pii_redactions"]["phones"] == 1
    assert rep["acronyms_discovered"].get("OCR") == "Optical Character Recognition"
    assert rep["grammar_triples_count"] >= 2
    assert rep["cross_doc_edges_count"] >= 1
