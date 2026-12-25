import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "tools/creative_pipeline_composer.py"
GRID_PATH = ROOT / "tools/creative_pipeline_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_creative_composer_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {MOD_PATH.name}: {violations}"


def test_creative_composer_domain_agnostic_naming_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    names = [MOD_PATH.stem.lower(), GRID_PATH.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_creative_composer_kenburns_ideation_and_consent_unit():
    sys.path.insert(0, str(ROOT / "tools"))
    import creative_pipeline_composer as mod

    grid = mod.load_grid(GRID_PATH)
    kb = mod.build_kenburns_plan(grid, "frame.png", "reel.mp4", "9x16", "zoom_in", 6, 30)
    assert kb["total_frames"] == 180
    assert "zoompan=" in kb["filtergraph"] and "1080x1920" in kb["filtergraph"]

    mat = mod.build_ideation_matrix(grid, "septic inspection")
    assert mat["total_angles"] == 30

    intake = mod.build_consent_intake_schema("HVAC operators", "https://example.org/optin")
    assert intake["privacy_policy"] == "explicit_opt_in_only_zero_unauthorized_scraping"
    assert intake["membership_questions"][2]["double_opt_in_required"] is True
