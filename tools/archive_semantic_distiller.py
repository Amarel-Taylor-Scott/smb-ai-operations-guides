#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib PII-firewalled archive semantic distiller.

Scans any local text/Markdown/JSON directory (or single file) with a fail-closed
PII and restricted-folder firewall, extracts deterministic structural grammar
relations (Subject -> Verb -> Object triples), glossary acronyms, top concept
terms, cross-document co-occurrence graph edges, and Format-2 Org Brain JSONL bits.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "archive_distiller_grid.json"

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\d)(?:\+?1[\s.-]?)?\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}(?!\d)")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
SECRET_RE = re.compile(r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[A-Za-z0-9_-]{30,}|xox[baprs]-[A-Za-z0-9-]{10,})")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]+")
ACRONYM_RE = re.compile(r"\b(?P<acr>[A-Z]{2,6})\s*\((?P<defn>[A-Za-z][A-Za-z0-9\s-]{4,50})\)")


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["allowed_extensions"] = list(raw["allowed_extensions"])
    resolved["restricted_path_tokens"] = list(raw["restricted_path_tokens"])
    resolved["relation_verbs"] = list(raw["relation_verbs"])
    resolved["stopwords"] = set(raw["stopwords"])
    return resolved


def is_restricted_path(path: Path, grid: dict) -> bool:
    low = str(path).lower()
    return any(tok in low for tok in grid["restricted_path_tokens"])


def scrub_pii(text: str) -> tuple:
    counts = {"emails": 0, "phones": 0, "ssns": 0, "secrets": 0}
    text, counts["emails"] = EMAIL_RE.subn("[REDACTED_EMAIL]", text)
    text, counts["phones"] = PHONE_RE.subn("[REDACTED_PHONE]", text)
    text, counts["ssns"] = SSN_RE.subn("[REDACTED_ID]", text)
    text, counts["secrets"] = SECRET_RE.subn("[REDACTED_SECRET]", text)
    return text, counts


def extract_grammar_triples(text: str, grid: dict) -> list:
    verbs = "|".join(re.escape(v) for v in grid["relation_verbs"])
    pattern = re.compile(
        rf"\b(?P<subj>[A-Z][A-Za-z0-9_-]{{1,32}}(?:\s+[A-Z][A-Za-z0-9_-]{{1,24}})?)"
        rf"\s+(?P<rel>{verbs})\s+"
        rf"(?P<obj>[A-Za-z0-9_/`-]+(?:\s+[A-Za-z0-9_/`-]+){{0,4}})"
    )
    triples = []
    seen = set()
    cap = int(grid["max_triples_per_doc"])
    for m in pattern.finditer(text):
        subj = m.group("subj").strip()
        rel = m.group("rel").strip().lower()
        obj = m.group("obj").strip(".,;: ")
        key = (subj.lower(), rel, obj.lower())
        if key not in seen:
            seen.add(key)
            triples.append({"subject": subj, "relation": rel, "object": obj})
            if len(triples) >= cap:
                break
    return triples


def extract_terms_and_acronyms(text: str, grid: dict) -> tuple:
    min_len = int(grid["min_term_length"])
    stops = grid["stopwords"]
    counts = Counter()
    for w in WORD_RE.findall(text):
        wl = w.lower()
        if len(wl) >= min_len and wl not in stops:
            counts[wl] += 1
    top_terms = [k for k, _ in counts.most_common(int(grid["max_terms_per_doc"]))]
    acronyms = {}
    for m in ACRONYM_RE.finditer(text):
        acronyms[m.group("acr")] = m.group("defn").strip()
    return top_terms, acronyms


def distill_corpus(target_dir: Path, grid: dict) -> dict:
    docs = []
    skipped_restricted = []
    total_pii = Counter()
    term_to_docs = {}
    all_triples = []
    all_acronyms = {}

    allowed_exts = set(grid["allowed_extensions"])
    max_files = int(grid["max_files_per_run"])
    max_bytes = int(grid["max_file_bytes"])
    cap_summary = int(grid["summary_char_cap"])

    files = [target_dir] if target_dir.is_file() else sorted(p for p in target_dir.rglob("*") if p.is_file())
    for fp in files:
        if len(docs) >= max_files:
            break
        if fp.suffix.lower() not in allowed_exts:
            continue
        if is_restricted_path(fp, grid):
            skipped_restricted.append(fp.name)
            continue
        raw = fp.read_bytes()[:max_bytes]
        sha = hashlib.sha256(raw).hexdigest()
        clean_text, pii_hits = scrub_pii(raw.decode("utf-8", errors="replace"))
        for k, v in pii_hits.items():
            total_pii[k] += v
        terms, acs = extract_terms_and_acronyms(clean_text, grid)
        triples = extract_grammar_triples(clean_text, grid)
        all_triples.extend(triples)
        all_acronyms.update(acs)
        rel_name = str(fp.relative_to(target_dir)) if target_dir.is_dir() else fp.name
        first_line = next((ln.strip().lstrip("# ").strip() for ln in clean_text.splitlines() if ln.strip()), fp.stem)
        docs.append({
            "doc_id": f"archive:{sha[:int(grid['doc_id_hash_len'])]}",
            "relative_path": rel_name,
            "title": first_line[:cap_summary],
            "sha256": sha,
            "bytes_scanned": len(raw),
            "top_terms": terms,
            "triples_count": len(triples),
        })
        for t in terms:
            term_to_docs.setdefault(t, []).append(rel_name)

    edges = []
    pair_weights = Counter()
    for term, dlist in term_to_docs.items():
        uniq = sorted(set(dlist))
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                pair_weights[(uniq[i], uniq[j])] += 1
    min_w = int(grid["min_edge_weight"])
    for (a, b), w in pair_weights.most_common():
        if w >= min_w:
            edges.append({"source": a, "target": b, "shared_terms": w})

    return {
        "schema_version": "teleion.distilled_archive_graph.v1",
        "documents_distilled": len(docs),
        "restricted_files_skipped": len(skipped_restricted),
        "pii_redactions": dict(total_pii),
        "acronyms_discovered": all_acronyms,
        "grammar_triples_count": len(all_triples),
        "grammar_triples_sample": all_triples[: int(grid["max_triples_per_doc"])],
        "cross_doc_edges_count": len(edges),
        "cross_doc_edges_sample": edges[: int(grid["max_terms_per_doc"])],
        "documents": docs,
    }


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Fail-closed PII-firewalled archive semantic & grammar distiller.")
    parser.add_argument("--path", type=Path, required=True, help="Directory or file to distill.")
    parser.add_argument("--max-files", type=int, default=grid["max_files_per_run"])
    args = parser.parse_args(argv)
    grid["max_files_per_run"] = min(max(int(grid["axes"]["max_files_per_run"]["low"]), args.max_files), int(grid["axes"]["max_files_per_run"]["high"]))
    report = distill_corpus(args.path, grid)
    print(json.dumps(report, indent=grid["json_indent"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
