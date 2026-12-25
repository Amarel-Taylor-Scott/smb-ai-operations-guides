import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "tools/forensic_signal_verifier.py"
GRID_PATH = ROOT / "tools/forensic_verifier_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_forensic_verifier_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {MOD_PATH.name}: {violations}"


def test_forensic_verifier_domain_agnostic_naming_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    names = [MOD_PATH.stem.lower(), GRID_PATH.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_forensic_verifier_enf_benford_and_solar_math():
    sys.path.insert(0, str(ROOT / "tools"))
    import forensic_signal_verifier as mod

    grid = mod.load_grid(GRID_PATH)
    ref, clip = mod.make_synthetic_enf_demo(grid)
    enf = mod.correlate_enf_series(ref, clip, grid)
    assert enf["matched"] is True
    assert enf["best_offset_samples"] == 135
    assert enf["best_pearson_r"] > 0.99

    ben = mod.benford_audit([120, 145, 190, 210, 250, 310, 420, 530, 640, 750, 860, 970, 1100, 1500, 2400], grid)
    assert ben["valid_count"] == 15
    assert ben["mad"] < 0.05

    sol = mod.solar_shadow_geometry(40.7128, -74.0060, "2026-06-21T16:30:00Z", grid)
    assert sol["daylight"] is True
    assert 50.0 < sol["solar_elevation_deg"] < 75.0
    assert sol["shadow_length_per_unit_height"] is not None
