import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LOCAL_PATH_RE = re.compile(r"(?:^|\s)/(?:home|Users)/[a-zA-Z0-9._-]+")
INVIS_RANGES = ((8203, 8204), (8206, 8207), (8234, 8238), (8288, 8303), (65279, 65279), (917504, 917631))


def test_all_111_guides_and_35_templates_indexed_and_clean():
    guides = sorted((ROOT / "guides").rglob("*.md"))
    templates = sorted((ROOT / "templates").rglob("*.md"))
    assert len(guides) == 111, f"expected 111 guides, found {len(guides)}"
    assert len(templates) == 35, f"expected 35 Grok Bot templates, found {len(templates)}"
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for g in guides + templates:
        rel = str(g.relative_to(ROOT))
        assert rel in readme, f"{rel} missing from README.md"
        txt = g.read_text(encoding="utf-8")
        assert len(txt) >= 500, f"{rel} too short"
        assert "\u2014" not in txt and "\u2013" not in txt, f"em/en dash found in {rel}"
        assert not LOCAL_PATH_RE.search(txt), f"local path leak in {rel}"
        assert not EMAIL_RE.findall(txt), f"email found in {rel}"
        assert not any(lo <= ord(c) <= hi for c in txt for lo, hi in INVIS_RANGES), f"invisible unicode in {rel}"


def test_all_33_jsonl_datasets_valid():
    specs = [
        ("oss_xgraph_codegraph_docgraph_32.jsonl", 32, "url"),
        ("github_hackathon_submissions_catalog.jsonl", 97, "url"),
        ("forensic_corroboration_apis_10.jsonl", 10, "probe_url"),
        ("oss_forensic_chronolocation_and_enf_20.jsonl", 20, "url"),
        ("oss_semantic_archive_and_kg_systems_18.jsonl", 18, "url"),
        ("creative_news_media_apis_23.jsonl", 23, "probe_url"),
        ("oss_creative_video_social_news_24.jsonl", 24, "url"),
        ("teleion_deterministic_creative_toolkits_40.jsonl", 40, "url"),
        ("zero_key_utility_normalization_apis_22.jsonl", 22, "probe_url"),
        ("oss_normalization_utility_systems_14.jsonl", 14, "url"),
        ("lawful_search_operators_and_dorks_64.jsonl", 64, "query_template"),
        ("github_24_programming_languages_swarm.jsonl", 1528, "url"),
        ("global_search_engines_and_archives.jsonl", 123, "home_url"),
        ("github_directories_and_systems_swarm.jsonl", 1949, "url"),
        ("grok_bot_template_library_1086.jsonl", 1086, "base_template"),
        ("smb_verticals_21_catalog.jsonl", 21, "guide"),
        ("github_business_systems_56.jsonl", 56, "url"),
        ("entity_archetype_stacks_8.jsonl", 8, "archetype_id"),
        ("public_company_sec_benchmarks.jsonl", 8, "sec_url"),
        ("bluecollar_trades_catalog_40.jsonl", 40, "guide"),
        ("grok_bot_templates.jsonl", 35, "file"),
        ("daily_ai_timeseries_cpu_feeds.jsonl", 22, "url"),
        ("marketing_creator_community_sources.jsonl", 15, "url"),
        ("timeseries_and_cpu_llm_reference_catalog.jsonl", 14, "url"),
        ("bluecollar_manual_to_ai_map.jsonl", 10, "template"),
        ("bluecollar_lead_search_tools.jsonl", 12, "url"),
        ("software_pricing.jsonl", 75, "url"),
        ("state_contractor_boards_50.jsonl", 52, "url"),
        ("portal_recipes_index.jsonl", 116, "target_url"),
        ("gov_portals.jsonl", 12, "url"),
        ("price_indexes.jsonl", 6, "url"),
        ("hidden_traps.jsonl", 22, "url"),
        ("decision_crossovers.jsonl", 18, "guide"),
    ]
    for name, min_rows, key in specs:
        rows = [
            json.loads(line)
            for line in (ROOT / "data" / name).read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        assert len(rows) >= min_rows, f"{name}: expected >= {min_rows}, got {len(rows)}"
        for r in rows[:50]:
            val = r.get(key, "")
            if "url" in key:
                assert val.startswith("https://"), f"{name}: bad url {val}"
            elif key in ("archetype_id", "query_template"):
                assert bool(val)
            else:
                assert (ROOT / val).is_file(), f"{name}: missing file {val}"


def test_all_116_deterministic_recipes_valid_and_anti_captcha_safe():
    files = sorted((ROOT / "recipes").glob("*.json"))
    assert len(files) == 116, f"expected 116 recipes, got {len(files)}"
    for fp in files:
        obj = json.loads(fp.read_text(encoding="utf-8"))
        assert obj["schema_version"] == "teleion.web_action_recipe.v1"
        assert obj["target_url"].startswith("https://")
        assert obj["captcha_policy"] == "halt_and_handoff_to_human"
        assert obj["respects_robots_txt"] is True
        assert isinstance(obj["steps"], list) and len(obj["steps"]) >= 1
        assert isinstance(obj["extract"], dict) and obj["extract"]
        assert isinstance(obj["verify"], dict) and obj["verify"].get("http_status") == 200
        if obj.get("captcha_detected_on_probe"):
            assert obj.get("human_checkpoint_before_submit") is True
            assert any(s.get("op") == "human_checkpoint" for s in obj["steps"])


def test_governance_files_present():
    assert (ROOT / "CREDITS.md").is_file()
    assert (ROOT / "CORRECTIONS.md").is_file()
    assert (ROOT / "LICENSE").is_file()
    assert (ROOT / ".github/workflows/safety-gate.yml").is_file()
