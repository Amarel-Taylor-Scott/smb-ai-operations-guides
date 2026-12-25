# CodeGraph, DocGraph & 8 X-Graph Connection-Discovery Architectures for AI Agents and Org Brains ($0)

Verified live on 2026-12-25. Flat vector search answers single-document lookups well, but misses structural connections: which code modules break if a schema changes, which policy memo supersedes an earlier contract, how two separate repositories solve the same problem, or which entity bridges three isolated folders. Pairing **CodeGraph**, **DocGraph**, and six specialized X-Graph variations unlocks multi-hop connection discovery.

## The 8 X-Graph connection-discovery variations
1. **CodeGraph (AST, Call Graphs & MCP Indexes):** `colbymchenry/codegraph` (81k+ stars), `tirth8205/code-review-graph` (33k+), `vitali87/code-graph-rag`, `CodeGraphContext/CodeGraphContext`, `tree-sitter/tree-sitter`, `ast-grep/ast-grep`, `joernio/joern`, `scip-code/scip`, `github/stack-graphs`, `facebookincubator/Glean`, `sverweij/dependency-cruiser`, `Jakedismo/codegraph-rust`, and `Amarel-Taylor-Scott/codemap`.
2. **DocGraph (Documents, Wikilinks & Knowledge Extraction):** `Graphify-Labs/graphify` (164k+ stars, code + docs + SQL + PDFs), `docling-project/docling-graph` (IBM Docling structured document-to-graph), `topoteretes/cognee`, `neo4j-labs/llm-graph-builder`, `logseq/logseq`, and `foambubble/foam`.
3. **Temporal / Episodic MemoryGraph (What Was True When):** `getzep/graphiti` (33k+ stars, bi-temporal entity/edge validity windows) and `thedotmack/claude-mem` (124k+ stars, persistent cross-session agent memory).
4. **Embedded & Dedicated Graph Engines:** `kuzudb/kuzu` (the DuckDB of Cypher property graphs, embedded & MIT), `FalkorDB/FalkorDB`, and `oxigraph/oxigraph` (embedded Rust RDF/SPARQL).
5. **DataLineageGraph (SQL & Pipeline Dependencies):** `tobymao/sqlglot` (column-level SQL lineage across 20+ dialects) and `OpenLineage/OpenLineage`.
6. **Entity & Investigative Graph:** `alephdata/aleph` (FollowTheMoney entities) and `moj-analytical-services/splink`.
7. **Graph Analytics & Visual Exploration:** `networkx/networkx` (hubs, bridges, communities), `cytoscape/cytoscape.js` (browser interactive exploration), and `gephi/gephi`.
8. **Cross-Layer Mixed Graph (Code <-> Docs <-> Ops):** Run our pure-stdlib CLI right now to link code imports, doc references, and shared concepts:
   ```bash
   python3 tools/universal_connection_grapher.py --path tools --mode code
   python3 tools/universal_connection_grapher.py --path guides/automation --mode doc --format mermaid
   ```

## All 32 live-verified CodeGraph, DocGraph & X-Graph GitHub systems

| Open-Source X-Graph System | Stars (2026-12-25) | Licence | Graph Family | Operational Role |
|---|---:|---|---|---|
| [`Graphify-Labs/graphify`](https://github.com/Graphify-Labs/graphify) | 164,955 | Apache-2.0 | `docgraph_ai` | Turn any codebase, with its docs, SQL schemas, configs, and PDFs, into a queryable knowledge graph. A /graphify skill for Claude Code, Cursor, Codex, and Gemini |
| [`thedotmack/claude-mem`](https://github.com/thedotmack/claude-mem) | 124,144 | Apache-2.0 | `docgraph_ai` | Persistent Context Across Sessions for Every Agent - Captures everything your agent does during sessions, compresses it with AI, and injects relevant context b |
| [`colbymchenry/codegraph`](https://github.com/colbymchenry/codegraph) | 81,171 | MIT | `codegraph_mcp` | Pre-indexed code knowledge graph, auto syncs on code changes, for Claude Code, Codex, Gemini, Cursor, OpenCode, AntiGravity, Kiro, CoPilot, and Hermes Agent : f |
| [`logseq/logseq`](https://github.com/logseq/logseq) | 46,067 | AGPL-3.0 | `docgraph_pkm` | Local-first open-source outliner & bidirectional Markdown/Org DocGraph knowledge base |
| [`topoteretes/cognee`](https://github.com/topoteretes/cognee) | 34,176 | Apache-2.0 | `docgraph_memory` | Modular ECL (Extract-Cognify-Load) memory graph engine turning docs and code into interconnected graphs |
| [`getzep/graphiti`](https://github.com/getzep/graphiti) | 33,925 | Apache-2.0 | `temporal_memory_graph` | Real-time bi-temporal knowledge graph framework for AI agents tracking changing facts & relations |
| [`tirth8205/code-review-graph`](https://github.com/tirth8205/code-review-graph) | 33,299 | MIT | `codegraph_mcp` | Local-first code intelligence graph for MCP and CLI. Builds a persistent map of your codebase so AI coding tools read only what matters, with benchmarked contex |
| [`tree-sitter/tree-sitter`](https://github.com/tree-sitter/tree-sitter) | 27,851 | MIT | `codegraph_ast` | Incremental multi-language AST parser foundation powering modern CodeGraph and symbol indexes |
| [`foambubble/foam`](https://github.com/foambubble/foam) | 17,553 | NOASSERTION | `docgraph_pkm` | Open-source VS Code Markdown wikilink & backlink DocGraph personal knowledge management system |
| [`networkx/networkx`](https://github.com/networkx/networkx) | 17,488 | NOASSERTION | `graph_algorithms` | Standard Python graph-analytics engine (PageRank, betweenness centrality, communities, shortest paths) |
| [`ast-grep/ast-grep`](https://github.com/ast-grep/ast-grep) | 17,216 | MIT | `codegraph_ast` | Fast Rust structural AST search, linting, and codemod engine across 20+ programming languages |
| [`cytoscape/cytoscape.js`](https://github.com/cytoscape/cytoscape.js) | 11,348 | MIT | `graph_visualization` | Open-source interactive browser graph visualization & network analysis library for exploring Org Brains |
| [`FalkorDB/FalkorDB`](https://github.com/FalkorDB/FalkorDB) | 10,591 | NOASSERTION | `graph_db` | Ultra-low-latency sparse-matrix GraphRAG database built for AI agent knowledge graphs |
| [`tobymao/sqlglot`](https://github.com/tobymao/sqlglot) | 9,903 | MIT | `data_lineage_graph` | Pure-Python SQL parser, transpiler, and column-level data lineage graph extractor across 20+ SQL dialects |
| [`sverweij/dependency-cruiser`](https://github.com/sverweij/dependency-cruiser) | 7,574 | MIT | `codegraph_deps` | Validate and visualize JavaScript/TypeScript module dependency graphs, cycles & orphan files |
| [`gephi/gephi`](https://github.com/gephi/gephi) | 6,742 | GPL-3.0 | `graph_visualization` | Desktop network visualization and community-detection explorer for million-edge graphs |
| [`vitali87/code-graph-rag`](https://github.com/vitali87/code-graph-rag) | 5,491 | MIT | `codegraph_mcp` | The ultimate RAG for your monorepo. Query, understand, and edit multi-language codebases with the power of AI and knowledge graphs |
| [`neo4j-labs/llm-graph-builder`](https://github.com/neo4j-labs/llm-graph-builder) | 5,348 | Apache-2.0 | `docgraph_builder` | Turn unstructured PDFs, web pages, and transcripts into queryable Neo4j knowledge graphs automatically |
| [`CodeGraphContext/CodeGraphContext`](https://github.com/CodeGraphContext/CodeGraphContext) | 4,512 | MIT | `codegraph_mcp` | An MCP server plus a CLI tool that indexes local code into a graph database to provide context to AI assistants. |
| [`kuzudb/kuzu`](https://github.com/kuzudb/kuzu) | 4,027 | MIT | `embedded_graph_db` | Embedded high-speed Cypher property-graph database (the DuckDB of graph databases, zero server needed) |
| [`joernio/joern`](https://github.com/joernio/joern) | 3,730 | Apache-2.0 | `codegraph_cpg` | Open-source Code Property Graph (AST + CFG + PDG) platform for deep structural & security code queries |
| [`OpenLineage/OpenLineage`](https://github.com/OpenLineage/OpenLineage) | 2,838 | Apache-2.0 | `data_lineage_graph` | Open standard and ecosystem for cross-pipeline dataset, job, and column-level lineage graphs |
| [`oxigraph/oxigraph`](https://github.com/oxigraph/oxigraph) | 2,137 | Apache-2.0 | `rdf_sparql_graph` | Fast embedded Rust RDF triple-store & SPARQL 1.1 query engine for semantic ontologies and linked data |
| [`facebookincubator/Glean`](https://github.com/facebookincubator/Glean) | 1,475 | NOASSERTION | `codegraph_index` | Meta's open-source system for collecting, deriving, and querying facts and graphs about source code |
| [`docling-project/docling-graph`](https://github.com/docling-project/docling-graph) | 1,023 | MIT | `docgraph_engine` | Transform unstructured documents into validated, rich and queryable knowledge graphs. |
| [`scip-code/scip`](https://github.com/scip-code/scip) | 961 | Apache-2.0 | `codegraph_index` | SCIP Code Intelligence Protocol for cross-repository code navigation, definitions & references |
| [`Jakedismo/codegraph-rust`](https://github.com/Jakedismo/codegraph-rust) | 938 | NOASSERTION | `codegraph_mcp` | 100% Rust implementation of code graphRAG with blazing fast AST+FastML parsing, surrealDB backend and advanced agentic code analysis tools through MCP for effic |
| [`github/stack-graphs`](https://github.com/github/stack-graphs) | 877 | Apache-2.0 | `codegraph_index` | GitHub's incremental, file-local scope-graph framework for precise cross-file symbol resolution |
| [`xnuinside/codegraph`](https://github.com/xnuinside/codegraph) | 517 | MIT | `codegraph_mcp` | Static Python dependency graph with interactive HTML visualization, massive object detection, and unlinked module analysis (no code execution). |
| [`diffbot/mcp-code-graph`](https://github.com/diffbot/mcp-code-graph) | 403 | MIT | `codegraph_mcp` | MCP Server for code graph analysis and visualization by CodeGPT |
| [`codegraph-ai/CodeGraph`](https://github.com/codegraph-ai/CodeGraph) | 194 | Apache-2.0 | `codegraph_mcp` | CodeGraph builds a semantic graph of your codebase : functions, classes, imports, call chains : and exposes it through 42 MCP tools, 38 languages, a VS Code ext |
| [`optave/ops-codegraph-tool`](https://github.com/optave/ops-codegraph-tool) | 110 | Apache-2.0 | `codegraph_mcp` | Code intelligence CLI : function-level dependency graph across 34 languages, 34-tool MCP server for AI agents, complexity metrics, architecture boundary enforce |

Machine-readable catalog: [`data/oss_xgraph_codegraph_docgraph_32.jsonl`](../../data/oss_xgraph_codegraph_docgraph_32.jsonl).
