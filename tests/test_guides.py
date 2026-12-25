import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

def test_all_30_guides_exist_and_indexed():
    guides = sorted((ROOT / "guides").rglob("*.md"))
    assert len(guides) == 30, f"expected 30 guides, found {len(guides)}"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for g in guides:
        rel = str(g.relative_to(ROOT))
        assert rel in readme, f"{rel} missing from README.md"
        txt = g.read_text(encoding="utf-8")
        assert len(txt) >= 500, f"{rel} too short"
        assert "\u2014" not in txt and "\u2013" not in txt, f"em/en dash found in {rel}"
        assert not re.search(r"(?:^|\s)/home/[a-zA-Z0-9_-]+", txt), f"local path leak in {rel}"
        assert not EMAIL_RE.findall(txt), f"email found in {rel}"

def test_jsonl_datasets_valid():
    for name, min_rows in [
        ("software_pricing.jsonl", 25),
        ("gov_portals.jsonl", 10),
        ("price_indexes.jsonl", 5),
    ]:
        rows = [
            json.loads(line)
            for line in (ROOT / "data" / name).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(rows) >= min_rows
        for r in rows:
            assert r.get("url", "").startswith("https://")
