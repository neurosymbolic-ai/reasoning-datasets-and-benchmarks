# Contributing to `neurosymbolic-ai/reasoning-datasets-and-benchmarks`

> 🤖 **Deep AI Research Synthesis — Community Corrections & New Benchmarks Welcome!**
> This benchmark catalog, its failure-mode taxonomy, and its category dossiers were synthesized using **Deep AI Research** against primary papers, leaderboards, and open-source evaluation repositories. Because dataset hosts, split sizes, and repository licenses evolve over time, **Pull Requests for corrections, leaderboard updates, and new contamination-audited benchmarks are warmly invited!**

## How to Add or Update a Benchmark

1. **Verify Primary Source & License:** Confirm the canonical paper/leaderboard/GitHub URL returns HTTP `200` and record the exact dataset/code license (`MIT`, `Apache-2.0`, `CC-BY-SA-4.0`, `Apple ASCL`, etc.).
2. **Document Concrete Pure-LLM Failure Modes:** Explain *why* unconstrained autoregressive token prediction struggles (e.g., `TC0` state-tracking ceiling, `NoOp` distractor sensitivity, open-world `UNKNOWN` collapse, or `AGM` belief inertia) and which neuro-symbolic pattern addresses it.
3. **Update Synchronized Files:**
   - [`README.md`](README.md)
   - [`data/reasoning-benchmarks-catalog.csv`](data/reasoning-benchmarks-catalog.csv)
   - The matching category dossier under `abstract-and-compositional/`, `deductive-and-fol-logic/`, `tool-calling-and-belief-revision/`, `planning-and-perturbed-math/`, or `formal-math-and-tabular/`.
