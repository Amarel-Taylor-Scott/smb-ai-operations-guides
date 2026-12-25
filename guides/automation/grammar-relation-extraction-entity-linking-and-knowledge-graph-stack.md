# Deterministic Grammar, Relation Extraction, Entity Linking & Knowledge Graph Stack ($0)

Verified live on 2026-12-25. Turning unstructured organizational archives into a queryable Org Brain requires more than flat vector chunks. Flat chunking loses who governs what, which policy supersedes an older draft, and how projects across five different drives connect.

## Four structural extraction layers you can run on CPU ($0 API spend)
1. **Universal Dependencies & Syntactic Grammar (`explosion/spaCy`, `stanfordnlp/stanza`):** Parse Subject-Verb-Object clauses, modal obligations (must, shall, prohibited), dates, and numeric scopes across 70+ human languages without LLM hallucination.
2. **Zero-Shot Custom-Schema NER (`urchade/GLiNER`):** Define domain-specific entity labels at query time (jurisdiction, statute, tool, workflow, defect, milestone) and run fast CPU inference over thousands of pages.
3. **Investigative Cross-Referencing & Record Linkage (`alephdata/aleph`, `moj-analytical-services/splink`):** FollowTheMoney schemas link organizations, filings, contracts, and assets across heterogeneous archives with verifiable source provenance.
4. **Community & Hierarchical Graph Summaries (`microsoft/graphrag`, `HKUDS/LightRAG`, `mem0ai/mem0`):** Cluster extracted triples into multi-level topic communities so global questions ("what systems exist across all drives?") answer accurately alongside point lookups.

## Teleion pure-stdlib building blocks
- Pair `tools/archive_semantic_distiller.py` with `Amarel-Taylor-Scott/org-brain-generator`, `medallion-org-brain-kit`, `hybrid-graph-mapper`, `multihop-contradiction-verifier`, `bm25lite`, and `rrfuse` for zero-dependency hybrid lexical + graph distillation.
