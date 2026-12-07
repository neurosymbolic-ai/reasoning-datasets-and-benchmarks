# Formal Theorem Proving (Lean 4) & Hybrid Financial/SQL Verification Benchmarks (MiniF2F, PutnamBench, TAT-QA, FinQA, BIRD)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Full CSV (`28` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Curated benchmark specifications, download links, and documented failure modes of standalone autoregressive models—demonstrating where external [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers), [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas), and [Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) provide decisive accuracy and soundness gains.

---

| Benchmark | Scale | Task Format | Why Pure Probabilistic LLMs Break | License |
| :--- | :--- | :--- | :--- | :---: |
| **[MiniF2F (Lean 4 / Isabelle / Metamath)](https://github.com/facebookresearch/miniF2F)** | `488 Olympiad & undergrad theorems` | Formal kernel-checked mathematical proof synthesis | Single-pass LLMs emit ill-typed tactics without compiler/kernel search feedback | `MIT` |
| **[PutnamBench (Lean 4 / Rocq / Isabelle)](https://github.com/trishullab/PutnamBench)** | `1,700+ formal Putnam competition formalizations` | Collegiate competition proof synthesis | <10% pass@1 for pure LLMs without formal tactic search | `MIT` |
| **[ProofNet](https://github.com/zhangir-azerbayev/ProofNet)** | `371 undergraduate pure math theorems` | Autoformalization & Lean proof synthesis (analysis, algebra, topology) | Autoformalization silently alters quantifiers, producing vacuous theorems | `MIT` |
| **[SMT-COMP Benchmarks (SMT-LIB)](https://smt-comp.github.io/)** | `100,000+ industrial SMT-LIB2 formulas` | QF_LIA, QF_BV, QF_SLIA, NRA satisfiability & UNSAT cores | LLMs guess SAT/UNSAT near random chance on >20-variable arithmetic constraints | `Open` |
| **[TAT-QA](https://github.com/NExTplusplus/TAT-QA)** | `16,552 financial report table+text QA` | Span extraction + unit scale + exact ratio/difference arithmetic | Unit-scale errors (millions vs thousands) & float rounding without symbolic operators | `MIT` |
| **[FinQA & ConvFinQA](https://github.com/czyssrs/FinQA)** | `8,281 S&P 500 earnings math programs` | Multi-step nested financial DSL program synthesis | Token-level arithmetic drifts on multi-step nested ratios | `MIT` |
| **[Spider 2.0 & BIRD-SQL](https://bird-bench.github.io/)** | `12,751 dirty enterprise DB Text-to-SQL queries` | Multi-join SQL synthesis with domain knowledge rules | Hallucinates column semantics & division-by-zero / NULL join semantics without schema ontologies | `CC-BY-SA-4.0` |
