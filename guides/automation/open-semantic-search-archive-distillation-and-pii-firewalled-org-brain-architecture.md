# Open Semantic Search Archive Distillation & PII-Firewalled Org Brain Architecture ($0)

Verified live on 2026-12-25. Organizations accumulate hundreds of gigabytes of historical PDFs, Word documents, spreadsheets, emails, and multi-year Google Drive folders. Dumping raw files into an LLM fails due to token limits, duplicate copies, and severe privacy leakage. An Open Semantic Search and Org Brain distillation pipeline converts raw archives into clean, linked, privacy-safe knowledge graphs.

## Five-stage fail-closed archive distillation pipeline
1. **Restricted-Path Quarantine (Before Reading a Byte):** Skip folders matching passwords, credentials, banking, tax, HR, or personal-doc patterns automatically (`tools/archive_distiller_grid.json`).
2. **Universal Format Parsing & OCR:** Parse PDFs, DOCX, PPTX, HTML, and scanned images offline via `apache/tika` (1,000+ formats), `docling-project/docling`, `paperless-ngx/paperless-ngx`, or `sist2app/sist2`.
3. **Fail-Closed PII & Secret Firewall:** Run `data-privacy-stack/presidio` (MIT, 12.6k+ stars) plus deterministic regex scrubbing to redact emails, phone numbers, SSNs, and API tokens before any chunk enters a search index or Org Brain.
4. **Grammar, Entity & Concept Graph Extraction:** Extract grammatical dependencies (`explosion/spaCy`, `stanfordnlp/stanza`), zero-shot custom ontology entities on CPU (`urchade/GLiNER`), and cross-document entity-relation knowledge graphs (`alephdata/aleph`, `microsoft/graphrag`, `HKUDS/LightRAG`).
5. **Hybrid Lexical + Semantic Retrieval:** Serve sub-50ms search combining exact BM25/keyword matching with dense vector similarity via `meilisearch/meilisearch`, `typesense/typesense`, `qdrant/qdrant`, `lancedb/lancedb`, or `opensemanticsearch/open-semantic-search`.

## Run the deterministic pure-stdlib distiller right now
```bash
python3 tools/archive_semantic_distiller.py --path guides/automation --max-files 20
```

## All 18 live-verified open-source archive, PII, grammar & knowledge-graph systems

| Open-Source System | Stars (2026-12-25) | Licence | Layer | Operational Role |
|---|---:|---|---|---|
| [`alephdata/aleph`](https://github.com/alephdata/aleph) | 2,536 | MIT | `investigative_archive` | OCCRP open-source investigative data archive, entity resolution, OCR, cross-referencing & FollowTheMoney graph |
| [`opensemanticsearch/open-semantic-search`](https://github.com/opensemanticsearch/open-semantic-search) | 1,241 | GPL-3.0 | `open_semantic_search` | Open Semantic Search engine for enterprise document archives, OCR, NER entity extraction & faceted search |
| [`sist2app/sist2`](https://github.com/sist2app/sist2) | 1,363 | GPL-3.0 | `archive_indexer` | Ultra-fast C/Elasticsearch local & archive file indexer with OCR, audio transcription & fuzzy semantic search |
| [`paperless-ngx/paperless-ngx`](https://github.com/paperless-ngx/paperless-ngx) | 49,719 | GPL-3.0 | `document_archive` | Self-hosted document management system with OCR, auto-tagging, correspondent/type classifiers & full-text search |
| [`apache/tika`](https://github.com/apache/tika) | 4,202 | Apache-2.0 | `document_parser` | Universal content analysis toolkit extracting text and metadata from 1,000+ file formats (PDF, DOCX, PPTX, PST, ZIP) |
| [`data-privacy-stack/presidio`](https://github.com/data-privacy-stack/presidio) | 12,644 | MIT | `pii_firewall` | Production context-aware PII & sensitive-entity detection and anonymization framework for text and images |
| [`explosion/spaCy`](https://github.com/explosion/spaCy) | 34,167 | MIT | `grammar_nlp` | Industrial-strength NLP library for dependency parsing, grammatical structure, POS tagging & custom NER |
| [`stanfordnlp/stanza`](https://github.com/stanfordnlp/stanza) | 7,960 | NOASSERTION | `grammar_nlp` | Multilingual 70+ language neural NLP pipeline for Universal Dependencies grammar parsing, lemmatization & NER |
| [`urchade/GLiNER`](https://github.com/urchade/GLiNER) | 4,403 | Apache-2.0 | `entity_extraction` | Zero-shot generalist Named Entity Recognition model extracting arbitrary custom ontology entities locally on CPU |
| [`microsoft/graphrag`](https://github.com/microsoft/graphrag) | 37,272 | MIT | `knowledge_graph` | Modular graph-based RAG system extracting entity-relation knowledge graphs and hierarchical community summaries |
| [`HKUDS/LightRAG`](https://github.com/HKUDS/LightRAG) | 41,328 | MIT | `knowledge_graph` | Fast lightweight incremental entity-relation knowledge graph + dual-level vector retrieval engine |
| [`meilisearch/meilisearch`](https://github.com/meilisearch/meilisearch) | 60,323 | NOASSERTION | `hybrid_search` | Lightning-fast typo-tolerant hybrid full-text + vector search engine in Rust for archive portals |
| [`typesense/typesense`](https://github.com/typesense/typesense) | 27,295 | GPL-3.0 | `hybrid_search` | Open-source typo-tolerant in-memory hybrid keyword + semantic vector search engine |
| [`qdrant/qdrant`](https://github.com/qdrant/qdrant) | 36,192 | Apache-2.0 | `vector_search` | High-performance Rust vector similarity search engine with payload filtering for hybrid knowledge bases |
| [`lancedb/lancedb`](https://github.com/lancedb/lancedb) | 12,145 | Apache-2.0 | `vector_search` | Serverless embedded multimodal vector + full-text database stored directly on disk/object storage |
| [`infiniflow/ragflow`](https://github.com/infiniflow/ragflow) | 95,892 | Apache-2.0 | `document_rag` | Deep document-understanding RAG engine with layout-aware table/PDF chunking and grounded citations |
| [`deepset-ai/haystack`](https://github.com/deepset-ai/haystack) | 27,329 | Apache-2.0 | `search_pipelines` | Composable open-source search, hybrid retrieval, document preprocessing and evaluation pipeline framework |
| [`mem0ai/mem0`](https://github.com/mem0ai/mem0) | 70,984 | Apache-2.0 | `agent_memory` | Universal structured long-term memory & entity-graph layer for AI agents and personal/org assistants |

Machine-readable table: [`data/oss_semantic_archive_and_kg_systems_18.jsonl`](../../data/oss_semantic_archive_and_kg_systems_18.jsonl).
