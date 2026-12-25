# Daily New LLMs, Papers, Benchmarks, Situations, and Trending GitHub Repos Radar

Verified on 2026-12-25. Hundreds of AI announcements hit social feeds every day, but most lack reproducible code, open weights, or contamination-checked scores. This guide establishes a strict zero-key daily radar across primary publication, model hub, benchmark, and repository feeds.

## Five daily zero-key primary sources (verified HTTP 200)

1. **Hugging Face Daily Papers API** (`https://huggingface.co/api/daily_papers?limit=5`): curated daily ML/LLM papers with upvotes, abstracts, and linked code/models (`recipes/pulse_hf_daily_papers.json`).
2. **arXiv Daily `cs.CL` and `cs.AI` Atom API** (`https://export.arxiv.org/api/query?search_query=cat:cs.CL+OR+cat:cs.AI&sortBy=submittedDate&sortOrder=descending&max_results=5`): raw daily preprints before media hype (`recipes/pulse_arxiv_llm_daily.json`).
3. **Hugging Face Trending Text-Generation Models & Datasets APIs**: daily new open weights, LoRAs, and eval datasets ranked by live `trendingScore` (`recipes/pulse_hf_trending_textgen.json`, `recipes/pulse_hf_trending_datasets.json`).
4. **GitHub Live Updated LLM Repositories API**: fresh open-source repos tagged `llm` sorted by push activity (`recipes/pulse_gh_trending_llm_repos.json`).
5. **Open Benchmark & Situation-Evaluation Harnesses**:
   - **EleutherAI `lm-evaluation-harness`** (`recipes/pulse_gh_lm_eval_harness_releases.json`)
   - **UK AISI `inspect_ai`** (`recipes/pulse_gh_inspect_ai_releases.json`)
   - **SWE-bench** (`recipes/pulse_gh_swebench_releases.json`)
   - **LiveBench** (monthly contamination-free questions: `https://github.com/LiveBench/LiveBench`)
   - **Situation & Verifier Audits**: pair public leaderboards with procedural situation and reward-integrity suites (`Amarel-Taylor-Scott/lobby-bench`, `Amarel-Taylor-Scott/lobby-conduct`, `Amarel-Taylor-Scott/blind-reward`).

## Four-question filter before upgrading any production model
1. Is the benchmark contamination-resistant (held-out dates, procedural situations, or private customer test cases)?
2. Does it report error bars / seed count and sample size (`N`), not a single cherry-picked prompt?
3. What is the real licence (Apache-2.0 / MIT vs non-commercial / restricted weights)?
4. Does it beat your current production model on cost-per-correct-answer at your actual latency ceiling?
