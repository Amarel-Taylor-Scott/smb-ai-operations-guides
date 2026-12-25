import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "tools/data_utility_normalizer.py"
GRID_PATH = ROOT / "tools/data_utility_grid.json"

ALLOWED_SCALARS = {0, 1, -1, 0.0, 1.0}
FORBIDDEN_INDUSTRY_TOKENS = ("real_estate", "healthcare", "fintech", "mortgage", "hospitality")


def test_data_utility_zero_hardcoded_magic_literals_ast_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            if node.value not in ALLOWED_SCALARS:
                violations.append((getattr(node, "lineno", 0), node.value))
    assert not violations, f"Hardcoded numeric literals found in {MOD_PATH.name}: {violations}"


def test_data_utility_domain_agnostic_naming_gate():
    tree = ast.parse(MOD_PATH.read_text(encoding="utf-8"))
    names = [MOD_PATH.stem.lower(), GRID_PATH.stem.lower()]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name.lower())
    for sym in names:
        for bad in FORBIDDEN_INDUSTRY_TOKENS:
            assert bad not in sym, f"Industry-coupled identifier {sym!r} contains {bad!r}"


def test_data_utility_url_builder_and_census_parser():
    sys.path.insert(0, str(ROOT / "tools"))
    import data_utility_normalizer as mod

    grid = mod.load_grid(GRID_PATH)
    url = mod.build_endpoint_url(grid, "census_address", {"address": "1600 Pennsylvania Ave NW, Washington, DC 20500"})
    assert "geocoding.geo.census.gov" in url and "Public_AR_Current" in url

    sample = {
        "result": {
            "addressMatches": [{
                "matchedAddress": "1600 PENNSYLVANIA AVE NW, WASHINGTON, DC, 20500",
                "coordinates": {"x": -77.0365, "y": 38.8977},
                "geographies": {
                    "Counties": [{"NAME": "District of Columbia", "GEOID": "11001"}],
                    "Census Tracts": [{"GEOID": "11001006202"}],
                },
            }]
        }
    }
    parsed = mod.summarize_result("census_address", sample, 5)
    assert parsed["matched"] is True
    assert parsed["standardized_address"] == "1600 PENNSYLVANIA AVE NW, WASHINGTON, DC, 20500"
    assert parsed["county_fips"] == "11001"
