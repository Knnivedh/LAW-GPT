# Changelog

All notable changes to LAW-GPT are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versioning follows [Semantic Versioning](https://semver.org/).

> **Draft.** The repository has no tagged releases yet (0 releases / 0 tags
> on GitHub as of December 2026). `v1.0.0` below is a release-notes draft
> describing the system as it exists; the date is filled in only when the
> tag is actually created. Do not back-date it.

## [Unreleased]

### Added
- `SECURITY.md` with a private vulnerability-reporting route.
- Issue templates (bug report, feature request) and a pull-request template.
- README section stating honest scale: live index 3,000+ precedents;
  156,000+ judgments = corpus/training scale, not the live index.
- Prominent "not legal advice" disclaimer in the README.

### Changed
- README rewritten for clarity: problem first, architecture, quickstart
  with `--recurse-submodules`, roadmap, contributing pointer.
- Removed unverifiable benchmark claims from the README until a
  reproducible evaluation (dataset + sample size + scoring method + raw
  outputs in `results/`) is published alongside them.

### Fixed
- _(fill in as fixes land; link the PR/issue for each entry)_

## [1.0.0] — DRAFT, date TBD on tagging

First tagged release of LAW-GPT, an Indian legal-AI assistant built on
hybrid agentic RAG. Maintainer: K N Nivedh Bhat (M.Tech by Research, DSAI,
IIIT Dharwad). Live demo: https://lawgpt-ai.pages.dev

### Added
- **Ask mode** — plain-language citizen legal consultation with a dynamic
  clarification loop that gathers missing facts before answering.
- **Judgment Analysis mode** — upload/paste a judgment; extract coram,
  ratio decidendi, and binding directives; ask follow-up questions.
- **Document Analyzer mode** — contract/deed risk audit with suggested
  counter-language for risky clauses.
- **Family Law mode** — guided multi-turn intake mapped to applicable
  statutes.
- **Courtroom Debate mode** — multi-agent adversarial simulation
  (petitioner counsel, respondent counsel, bench).
- **Hybrid retrieval** — dense vector search (ChromaDB locally; Zilliz
  Cloud / Milvus in deployment) + BM25 sparse search, merged with
  Reciprocal Rank Fusion (RRF) and re-ranking.
- **Hallucination firewall** — final gate that flags/removes claims and
  citations not supported by retrieved sources.
- **Live index of 3,000+ Indian precedents** in the deployed system.
  (Corpus/training scale behind the pipeline: 156,000+ judgments — a
  different number from the live index, stated separately everywhere.)
- FastAPI backend, Next.js frontend (submodule), Docker support
  (`Dockerfile`, `docker-compose.yml`), `.env.example` configuration.
- `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`.
- MIT licence.

### Known limitations (stated honestly at release)
- Live index (3,000+ precedents) is far smaller than the corpus scale;
  coverage gaps will produce "not found" or incomplete answers.
- No published, reproducible accuracy benchmark yet — treat any earlier
  percentage claims as superseded until the benchmark in
  `ground_truth_benchmark/` is published with method and raw outputs.
- Output is legal *information*, not legal advice; citations must be
  verified against original sources.
- Fresh-clone setup still requires the contributor's own LLM/vector-store
  keys; a no-key sample-data demo is on the roadmap.

[Unreleased]: https://github.com/Knnivedh/LAW-GPT/compare/HEAD...HEAD
<!-- Replace with real compare links once v1.0.0 is tagged:
[1.0.0]: https://github.com/Knnivedh/LAW-GPT/releases/tag/v1.0.0
-->
