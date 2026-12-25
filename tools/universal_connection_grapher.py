#!/usr/bin/env python3
"""Universal, grid-governed, pure-stdlib CodeGraph + DocGraph + Cross-Graph engine.

Builds navigable connection graphs from any local repository or documentation folder:
- mode=code: parses Python ASTs to map modules, classes, functions, imports, and symbol calls.
- mode=doc: parses Markdown/text links, backticks/file references, and shared-concept bridges.
- mode=mixed: fuses CodeGraph + DocGraph and discovers cross-layer doc-to-code references.
Reports hubs, bridge nodes, orphan/unconnected files, connected components, missing-link
suggestions, and emits GraphJSON or Mermaid flowchart output.
"""
import argparse
import ast
import json
import re
from collections import Counter, deque
from pathlib import Path

DEFAULT_GRID_PATH = Path(__file__).resolve().parent / "connection_graph_grid.json"

MD_LINK_RE = re.compile(r"\[[^\]]+\]\((?P<target>[^)#\s]+)")
BACKTICK_FILE_RE = re.compile(r"`(?P<ref>[A-Za-z0-9_./-]+\.(?:py|md|json|jsonl))`")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]+")


def load_grid(grid_path: Path) -> dict:
    raw = json.loads(grid_path.read_text(encoding="utf-8"))
    resolved = {k: v["default"] for k, v in raw["axes"].items()}
    resolved["axes"] = raw["axes"]
    resolved["code_extensions"] = list(raw["code_extensions"])
    resolved["doc_extensions"] = list(raw["doc_extensions"])
    resolved["stopwords"] = set(raw["stopwords"])
    return resolved


def extract_code_facts(path: Path, text: str) -> dict:
    imports = set()
    defs = []
    calls = set()
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return {"imports": [], "defs": [], "calls": []}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            defs.append(node.name)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                calls.add(node.func.id)
            elif isinstance(node.func, ast.Attribute):
                calls.add(node.func.attr)
    return {"imports": sorted(imports), "defs": sorted(set(defs)), "calls": sorted(calls)}


def extract_doc_facts(text: str, grid: dict) -> dict:
    links = [m.group("target") for m in MD_LINK_RE.finditer(text)]
    refs = [m.group("ref") for m in BACKTICK_FILE_RE.finditer(text)]
    min_len = int(grid["min_term_len"])
    stops = grid["stopwords"]
    counts = Counter()
    for w in WORD_RE.findall(text):
        wl = w.lower()
        if len(wl) >= min_len and wl not in stops:
            counts[wl] += 1
    terms = [k for k, _ in counts.most_common(int(grid["top_terms_per_doc"]))]
    return {"links": sorted(set(links)), "refs": sorted(set(refs)), "terms": terms}


def connected_components(node_ids: list, edges: list) -> list:
    adj = {n: set() for n in node_ids}
    for e in edges:
        s, t = e["source"], e["target"]
        if s in adj and t in adj:
            adj[s].add(t)
            adj[t].add(s)
    seen = set()
    comps = []
    for n in node_ids:
        if n in seen:
            continue
        comp = []
        q = deque([n])
        seen.add(n)
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nxt in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
        comps.append(sorted(comp))
    comps.sort(key=lambda c: (-len(c), c[0]))
    return comps


def build_graph(root: Path, mode: str, grid: dict) -> dict:
    code_exts = set(grid["code_extensions"])
    doc_exts = set(grid["doc_extensions"])
    max_files = int(grid["max_files"])
    max_bytes = int(grid["max_file_bytes"])

    nodes = {}
    stem_to_id = {}
    name_to_id = {}
    def_to_ids = {}
    term_to_docs = {}

    files = sorted(p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts)
    for fp in files:
        if len(nodes) >= max_files:
            break
        ext = fp.suffix.lower()
        is_code = ext in code_exts
        is_doc = ext in doc_exts
        if mode == "code" and not is_code:
            continue
        if mode == "doc" and not is_doc:
            continue
        if mode == "mixed" and not (is_code or is_doc):
            continue
        rel = str(fp.relative_to(root))
        raw_text = fp.read_bytes()[:max_bytes].decode("utf-8", errors="replace")
        ntype = "code" if is_code else "doc"
        entry = {"id": rel, "kind": ntype, "stem": fp.stem}
        if is_code:
            entry["code"] = extract_code_facts(fp, raw_text)
            for d in entry["code"]["defs"]:
                def_to_ids.setdefault(d, []).append(rel)
        else:
            entry["doc"] = extract_doc_facts(raw_text, grid)
            for t in entry["doc"]["terms"]:
                term_to_docs.setdefault(t, []).append(rel)
        nodes[rel] = entry
        stem_to_id.setdefault(fp.stem, rel)
        name_to_id.setdefault(fp.name, rel)

    edges = []
    seen_edges = set()

    def add_edge(src: str, dst: str, rel_kind: str, weight: int):
        if src == dst or src not in nodes or dst not in nodes:
            return
        key = (src, dst, rel_kind)
        if key not in seen_edges:
            seen_edges.add(key)
            edges.append({"source": src, "target": dst, "relation": rel_kind, "weight": weight})

    # 1. Explicit CodeGraph edges (imports & shared symbol calls)
    for nid, n in nodes.items():
        if n["kind"] == "code":
            for imp in n["code"]["imports"]:
                if imp in stem_to_id:
                    add_edge(nid, stem_to_id[imp], "imports", 1)
            for cal in n["code"]["calls"]:
                for target_id in def_to_ids.get(cal, []):
                    add_edge(nid, target_id, "calls_symbol", 1)

    # 2. Explicit DocGraph & Cross-Graph (doc -> doc or doc -> code references)
    for nid, n in nodes.items():
        if n["kind"] == "doc":
            for target in n["doc"]["links"] + n["doc"]["refs"]:
                base = Path(target).name
                if target in nodes:
                    add_edge(nid, target, "references", 1)
                elif base in name_to_id:
                    add_edge(nid, name_to_id[base], "references", 1)

    # 3. Shared-concept DocGraph edges (implicit semantic connection discovery!)
    pair_shared = Counter()
    for term, dlist in term_to_docs.items():
        uniq = sorted(set(dlist))
        for i in range(len(uniq)):
            for j in range(i + 1, len(uniq)):
                pair_shared[(uniq[i], uniq[j])] += 1
    min_shared = int(grid["min_shared_terms"])
    for (a, b), w in pair_shared.most_common():
        if w >= min_shared:
            add_edge(a, b, "shared_concepts", w)

    degree = Counter()
    for e in edges:
        degree[e["source"]] += 1
        degree[e["target"]] += 1

    node_ids = sorted(nodes.keys())
    hubs = [{"id": nid, "kind": nodes[nid]["kind"], "degree": degree[nid]} for nid in sorted(node_ids, key=lambda x: (-degree[x], x))[: int(grid["top_hubs_limit"])]]
    orphans = [nid for nid in node_ids if degree[nid] == 0]
    comps = connected_components(node_ids, edges)

    return {
        "schema_version": "teleion.connection_graph.v1",
        "mode": mode,
        "nodes_count": len(nodes),
        "edges_count": len(edges),
        "connected_components_count": len(comps),
        "largest_component_size": len(comps[0]) if comps else 0,
        "orphans_count": len(orphans),
        "orphans_sample": orphans[: int(grid["top_hubs_limit"])],
        "top_hubs": hubs,
        "edges_sample": edges[: int(grid["max_mermaid_edges"])],
    }


def render_mermaid(graph: dict, grid: dict) -> str:
    lines = ["flowchart LR"]
    cap = int(grid["max_mermaid_edges"])
    id_map = {}

    def safe_id(raw: str) -> str:
        if raw not in id_map:
            id_map[raw] = f"N{len(id_map)}"
        return id_map[raw]

    for e in graph["edges_sample"][:cap]:
        s_id = safe_id(e["source"])
        t_id = safe_id(e["target"])
        lines.append(f'  {s_id}["{Path(e["source"]).name}"] -->|{e["relation"]}| {t_id}["{Path(e["target"]).name}"]')
    return "\n".join(lines)


def main(argv=None) -> int:
    grid = load_grid(DEFAULT_GRID_PATH)
    parser = argparse.ArgumentParser(description="Universal pure-stdlib CodeGraph + DocGraph connection discoverer.")
    parser.add_argument("--path", type=Path, required=True)
    parser.add_argument("--mode", choices=["code", "doc", "mixed"], default="mixed")
    parser.add_argument("--format", choices=["json", "mermaid"], default="json")
    args = parser.parse_args(argv)
    g = build_graph(args.path, args.mode, grid)
    if args.format == "mermaid":
        print(render_mermaid(g, grid))
    else:
        print(json.dumps(g, indent=grid["json_indent"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
