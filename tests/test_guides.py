import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LOCAL_PATH_RE = re.compile(r"(?:^|\s)/(?:home|Users)/[a-zA-Z0-9._-]+")
INVIS_RANGES = ((8203, 8207), (8234, 8238), (8288, 8303), (65279, 65279), (917504, 917631))


def test_all_46_guides_indexed_and_clean():
    guides = sorted((ROOT / "guides").rglob("*.md"))
    assert len(guides) == 46, f"expected 46 guides, found {len(guides)}"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for g in guides:
        rel = str(g.relative_to(ROOT))
        assert rel in readme, f"{rel} missing from README.md"
        txt = g.read_text(encoding="utf-8")
        assert len(txt) >= 500, f"{rel} too short"
        assert "\u2014" not in txt and "\u2013" not in txt, f"em/en dash found in {rel}"
        assert not LOCAL_PATH_RE.search(txt), f"local path leak in {rel}"
        assert not EMAIL_RE.findall(txt), f"email found in {rel}"
        assert not any(lo <= ord(c) <= hi for c in txt for lo, hi in INVIS_RANGES), f"invisible unicode in {rel}"


def test_all_6_jsonl_datasets_valid():
    specs = [
        ("software_pricing.jsonl", 55, "url"),
        ("state_contractor_boards_50.jsonl", 52, "url"),
        ("gov_portals.jsonl", 12, "url"),
        ("price_indexes.jsonl", 6, "url"),
        ("hidden_traps.jsonl", 16, "url"),
        ("decision_crossovers.jsonl", 12, "guide"),
    ]
    for name, min_rows, key in specs:
        rows = [
            json.loads(line)
            for line in (ROOT / "data" / name).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(rows) >= min_rows, f"{name}: expected >= {min_rows}, got {len(rows)}"
        for r in rows:
            val = r.get(key, "")
            if key == "url":
                assert val.startswith("https://"), f"{name}: bad url {val}"
            else:
                assert (ROOT / val).is_file(), f"{name}: missing guide {val}"


def test_governance_files_present():
    assert (ROOT / "CREDITS.md").is_file()
    assert (ROOT / "CORRECTIONS.md").is_file()
    assert (ROOT / "LICENSE").is_file()
    assert (ROOT / ".github/workflows/safety-gate.yml").is_file()
