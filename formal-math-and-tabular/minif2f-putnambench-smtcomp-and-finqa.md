# Formal Theorem Proving (`Lean 4` / `SMT`) & Hybrid Financial / SQL Verification Benchmarks (`MiniF2F`, `PutnamBench`, `ProofNet`, `SMT-COMP`, `TAT-QA`, `FinQA`, `BIRD-SQL`, `Spider 2.0`)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Master CSV (`29` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Where natural-language benchmarks suffer from ambiguous grading, **formal proof kernels (`Lean 4`, `Isabelle`, `Rocq`), `SMT-LIB2` solvers (`Z3`, `cvc5`), financial DSL executors (`TAT-QA`, `FinQA`), and enterprise SQL execution suites (`BIRD-SQL`, `Spider 2.0`) provide binary, ungameable verification oracles**.

---

## 1. Benchmark Specifications & Failure Modes

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[MiniF2F (Lean 4 / Isabelle / Metamath)](https://github.com/facebookresearch/miniF2F)** | `488 Olympiad, AMC, AIME & undergraduate theorems` | Formal proof-kernel-verified mathematical tactic synthesis | Single-pass LLMs emit ill-typed or non-terminating tactics without interactive proof-kernel feedback | `MIT` |
| **[PutnamBench (Lean 4 / Isabelle / Rocq)](https://github.com/trishullab/PutnamBench)** | `640+ Putnam problems (~1,700+ multi-prover formalizations)` | Collegiate competition proof synthesis & natural-valued answer verification | <10% single-pass solve rate for pure LLMs without MCTS / symbolic tactic search | `Apache-2.0 / MIT` |
| **[ProofNet](https://github.com/zhangir-azerbayev/ProofNet)** | `371 undergraduate pure math theorems` | NL-to-Lean autoformalization & formal proof synthesis across analysis, algebra & topology | Autoformalization silently flips quantifiers or hypotheses, yielding vacuous or unprovable statements | `MIT` |
| **[SMT-COMP Benchmarks (SMT-LIB)](https://smt-comp.github.io/)** | `100,000+ industrial & verification SMT-LIB2 formulas` | QF_LIA, QF_LRA, QF_BV, QF_SLIA & NRA satisfiability + UNSAT core extraction | Autoregressive token guessing approaches random chance on >20-variable linear/bit-vector systems | `Open / Multi-License` |
| **[TAT-QA (ACL 2021)](https://github.com/NExTplusplus/TAT-QA)** | `16,552 QA pairs over 2,757 hybrid financial reports` | Table+prose span extraction, unit-scale detection & exact ratio/difference arithmetic | Unit-scale confusion (thousands vs millions) & floating-point drift without TAGOP-style host arithmetic | `MIT` |
| **[FinQA & ConvFinQA](https://github.com/czyssrs/FinQA)** | `8,281 S&P 500 earnings QA pairs with executable DSL programs` | Multi-step nested financial DSL program synthesis over earnings tables & notes | Direct token arithmetic drifts on nested percentage-change ratios unless compiled to a symbolic DSL | `MIT` |
| **[BIRD-SQL](https://bird-bench.github.io/)** | `12,751 Text-to-SQL pairs across 95 dirty databases (33.4 GB)` | Multi-join SQL synthesis requiring external domain-knowledge formulas & dirty-value handling | Hallucinates join paths, NULL/division-by-zero handling & business KPIs without explicit domain ontologies | `CC-BY-SA-4.0` |
| **[Spider 2.0 (ICLR 2025 Oral)](https://github.com/xlang-ai/Spider2)** | `632 real enterprise Snowflake / BigQuery / dbt workflows` | 100+-line multi-step SQL & codebase navigation over 1,000+-column enterprise schemas | Severe schema-linking & multi-CTE drift without governed semantic layers and execution feedback | `CC-BY-SA-4.0` |

---

## 2. Production Architecture Pairings

1. **Kernel-Gated Theorem & Autoformalization Loops (`MiniF2F`, `PutnamBench`, `ProofNet`, `SMT-COMP`):**
   - Systems such as `AlphaProof + Lean 4` ([`alphaproof-lean4.md`](https://github.com/neurosymbolic-ai/frameworks-and-architectures/blob/main/solver-guided-discovery/alphaproof-lean4.md)) and SMT-backed policy verifiers (`AWS Automated Reasoning`, `Z3` critics in [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)) treat the proof kernel as an infallible step-level environment: invalid tactics are rejected immediately, achieving `0%` false-theorem acceptance.
   - On `ProofNet`, mitigate autoformalization quantifier drift via back-translation consistency checks and counterexample model finding (`Nitpick` / `Z3`).
2. **Hybrid Span-to-DSL Financial Reasoning (`TAT-QA` & `FinQA`):**
   - Separate neural span and unit-scale extraction (`TAGOP` / `INT8` span symbolizers in [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)) from deterministic host-language ratio/sum execution so millions-vs-thousands scale factors and rounding rules are never left to next-token probabilities.
3. **Ontology-Grounded Enterprise SQL (`BIRD-SQL` & `Spider 2.0`):**
   - Across `95` dirty `BIRD-SQL` databases and `1,000+`-column `Spider 2.0` Snowflake/BigQuery warehouses, pair explicit semantic ontologies (`NVIDIA Auto Ontology` / `W3C SHACL` in [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)) with `SQLGlot` AST gates, DB-role `FORCE ROW LEVEL SECURITY`, or fixed manifest query templates ([`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)).
