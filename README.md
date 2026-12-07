# AI Reasoning Datasets & Verification Benchmarks — Where Pure LLMs Break (`28` Open Benchmarks) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Static trivia benchmarks (`MMLU`, standard `GSM8K`) saturate through pre-training memorization while hiding catastrophic reasoning failures in production. This repository curates **`28` downloadable, peer-reviewed evaluation datasets** across **abstract program synthesis, First-Order Logic, stateful tool calling, belief revision, `PDDL` planning, and `Lean 4` theorem proving** that separate genuine symbolic/hybrid reasoning from surface pattern matching.

> **🧭 Quick Navigation:**
> - **🌐 Searchable Web Table (GitHub Pages):** [neurosymbolic-ai.github.io/reasoning-datasets-and-benchmarks](https://neurosymbolic-ai.github.io/reasoning-datasets-and-benchmarks/)
> - **📊 Master CSV (`28` Benchmarks):** [`data/reasoning-benchmarks-catalog.csv`](data/reasoning-benchmarks-catalog.csv)
> - **🐍 `GSM-Symbolic` Perturbation Demo:** [`examples/gsm_symbolic_perturbation_demo.py`](examples/gsm_symbolic_perturbation_demo.py) (`python3 examples/gsm_symbolic_perturbation_demo.py`)
> - **🔗 `neurosymbolic-ai` Sister Repos:** [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [`frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures) · [`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)

---

## List 1. Abstract & Compositional ([Deep-Dive Table →](abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[ARC-AGI-1 & ARC-AGI-2](https://arcprize.org/)** | `1,000+ novel visual grids` | Few-shot 2D grid transformation synthesis | Pre-trained skill memorization collapses on unseen compositional rules without test-time program search | `Apache-2.0` |
| **[SCAN (Lake & Baroni)](https://github.com/brendenlake/SCAN)** | `20,910 command-action pairs` | Compositional navigation instruction transduction | Fails length & primitive-recombination splits ('jump twice' unseen compositions) | `MIT` |
| **[COGS (Kim & Linzen)](https://github.com/najoungkim/COGS)** | `24k train / 21k gen` | NL sentence -> lambda-calculus semantic logical form | Breaks on deeper recursion depth & subject-to-object structural role swaps | `MIT` |
| **[BIG-Bench Hard (BBH — Algorithmic)](https://github.com/suzgunmirac/BIG-Bench-Hard)** | `23 hard multi-step tasks` | Boolean expressions, Dyck parentheses, tracking shuffled objects | State-tracking drift past 5–7 sequential swaps without external state memory | `Apache-2.0` |
| **[Bongard-LOGO](https://github.com/NVlabs/Bongard-LOGO)** | `12,000 procedural concept tasks` | 6 positive vs 6 negative shapes -> symbolic rule | Confuses superficial pixel similarity with exact topological/program invariants | `BSD-3` |

---

## List 2. Deductive & First-Order Logic ([Deep-Dive Table →](deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[FOLIO (Yale)](https://github.com/Yale-LILY/FOLIO)** | `1,430 expert NL+FOL pairs` | NL premises + parallel FOL -> True / False / Unknown | Hallucinates True/False when premises logically entail UNKNOWN (open-world) | `CC-BY-SA-4.0` |
| **[PrOntoQA & PrOntoQA-OOD](https://github.com/asaparov/prontoqa)** | `Synthetic counterfactual ontologies` | Multi-hop Modus Ponens over fictional ontologies ('Wumpus') | World-knowledge contamination overrides explicit counterfactual axioms; unfaithful CoT leaps | `Apache-2.0` |
| **[ProofWriter (AllenAI)](https://allenai.org/data/proofwriter)** | `500k+ 0-to-5-hop theories` | Explicit proof-tree generation under CWA & OWA | Accuracy degrades sharply at >=4 proof hops & under Open-World UNKNOWN | `CC-BY-4.0` |
| **[LogicNLI](https://aclanthology.org/2021.emnlp-main.303/)** | `30,000 FOL-verified NLI instances` | Entailment, contradiction, neutral & paradox disentangled from commonsense | Relies on lexical overlap shortcuts rather than quantifier/negation binding | `Open` |
| **[BoardgameQA](https://storage.googleapis.com/gresearch/BoardgameQA/BoardgameQA.zip)** | `Defeasible rulebooks + preferences` | Reasoning with contradictory rules & priority exceptions | Fails non-monotonic rule-priority overrides (solved cleanly by ASP/Defeasible logic) | `Apache-2.0` |
| **[CLUTRR](https://github.com/facebookresearch/clutrr)** | `k=2..10 relational hops` | Kinship graph induction & compositional Horn chains | Collapses on unseen longer relational path lengths (k > 6) | `CC-BY-NC-4.0` |
| **[StepGame](https://github.com/ZhengxiangShi/StepGame)** | `1-to-10-hop 2D spatial chains` | Multi-hop qualitative spatial coordinate deduction | Coordinate vector accumulation errors without symbolic grid/ASP grounding | `MIT` |

---

## List 3. Tool Calling & Belief Revision ([Deep-Dive Table →](tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[UC Berkeley BFCL V4](https://gorilla.cs.berkeley.edu/leaderboard.html)** | `3,829 AST, multi-turn & distractor tests` | Live/multi-turn function calling, missing params, irrelevance abstention | Drops required parameters, calls distractor APIs, or hallucinates args instead of abstaining | `Apache-2.0` |
| **[tau-bench (Sierra)](https://github.com/sierra-research/tau-bench)** | `Multi-turn retail & airline DB policies` | Stateful tool execution under strict written company policy rules | pass^8 reliability drops below 25–40% as LLMs violate refund/booking policy invariants | `MIT` |
| **[AGM-Bench (ICLR 2026)](https://openreview.net/)** | `Single & iterated belief updates` | AGM Contraction, Revision, Inclusion & Preservation tests | Violates Inclusion/Preservation & retains retracted 'Zombie' conclusions in context | `Open` |
| **[ToolSandbox (Apple)](https://github.com/apple/ToolSandbox)** | `Stateful Python execution milestones` | Implicit state dependencies & insufficient-information traps | Executes mutating tools before checking state preconditions | `AML / Open` |

---

## List 4. Planning & Perturbed Math ([Deep-Dive Table →](planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[PlanBench (Kambhampati / Yochan)](https://github.com/karthikv792/LLMs-Planning)** | `IPC Blocksworld, Logistics & Mystery` | Plan generation, optimality, replanning & verification | Standalone LLMs hallucinate illegal precondition transitions (collapses to <5% on Mystery Blocksworld) | `MIT` |
| **[Mystery Blocksworld](https://github.com/karthikv792/LLMs-Planning)** | `Isomorphic PDDL with randomized names` | Exact same STRIPS logic with English nouns masked | Proves LLMs rely on surface word memorization rather than symbolic state-space search | `MIT` |
| **[GSM-Symbolic (Apple)](https://github.com/apple/ml-gsm-symbolic)** | `5,000+ symbolic math instantiations + NoOp` | Parameterized GSM8K templates + irrelevant NoOp clauses | Up to 65% accuracy drop when a single irrelevant numeric sentence ('NoOp') is added! | `MIT` |
| **[Faith and Fate (Dziri et al.)](https://github.com/nouhadziri/faith-and-fate)** | `Multi-digit multiplication, logic grid & DP` | Scaling reasoning graph width & depth systematically | Exponential accuracy decay p^k as computation-graph depth exceeds training distribution | `MIT` |
| **[LiveCodeBench](https://livecodebench.github.io/)** | `Continuously updated LeetCode/AtCoder/Codeforces` | Contamination-free algorithmic synthesis, repair & execution | Exposes huge gap between memorized pre-cutoff code and novel algorithmic invariants | `MIT` |

---

## List 5. Formal Proofs & Hybrid Tabular ([Deep-Dive Table →](formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[MiniF2F (Lean 4 / Isabelle / Metamath)](https://github.com/facebookresearch/miniF2F)** | `488 Olympiad & undergrad theorems` | Formal kernel-checked mathematical proof synthesis | Single-pass LLMs emit ill-typed tactics without compiler/kernel search feedback | `MIT` |
| **[PutnamBench (Lean 4 / Rocq / Isabelle)](https://github.com/trishullab/PutnamBench)** | `1,700+ formal Putnam competition formalizations` | Collegiate competition proof synthesis | <10% pass@1 for pure LLMs without formal tactic search | `MIT` |
| **[ProofNet](https://github.com/zhangir-azerbayev/ProofNet)** | `371 undergraduate pure math theorems` | Autoformalization & Lean proof synthesis (analysis, algebra, topology) | Autoformalization silently alters quantifiers, producing vacuous theorems | `MIT` |
| **[SMT-COMP Benchmarks (SMT-LIB)](https://smt-comp.github.io/)** | `100,000+ industrial SMT-LIB2 formulas` | QF_LIA, QF_BV, QF_SLIA, NRA satisfiability & UNSAT cores | LLMs guess SAT/UNSAT near random chance on >20-variable arithmetic constraints | `Open` |
| **[TAT-QA](https://github.com/NExTplusplus/TAT-QA)** | `16,552 financial report table+text QA` | Span extraction + unit scale + exact ratio/difference arithmetic | Unit-scale errors (millions vs thousands) & float rounding without symbolic operators | `MIT` |
| **[FinQA & ConvFinQA](https://github.com/czyssrs/FinQA)** | `8,281 S&P 500 earnings math programs` | Multi-step nested financial DSL program synthesis | Token-level arithmetic drifts on multi-step nested ratios | `MIT` |
| **[Spider 2.0 & BIRD-SQL](https://bird-bench.github.io/)** | `12,751 dirty enterprise DB Text-to-SQL queries` | Multi-join SQL synthesis with domain knowledge rules | Hallucinates column semantics & division-by-zero / NULL join semantics without schema ontologies | `CC-BY-SA-4.0` |

---

## Subdirectory Index
- **[`abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md`](abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md)** — Abstract Reasoning & Compositional Generalization Benchmarks (ARC-AGI, SCAN, COGS, BBH, Bongard-LOGO)
- **[`deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md`](deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md)** — Formal Deductive, FOL & Non-Monotonic Logic Benchmarks (FOLIO, PrOntoQA, ProofWriter, BoardgameQA, CLUTRR)
- **[`tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md`](tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md)** — Deterministic Tool Calling, Policy Compliance & Belief Revision Benchmarks (BFCL V4, tau-bench, AGM-Bench, ToolSandbox)
- **[`planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md`](planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md)** — Automated PDDL Planning & Symbolic Math Perturbation Benchmarks (PlanBench, Mystery Blocksworld, GSM-Symbolic)
- **[`formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md`](formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md)** — Formal Theorem Proving (Lean 4) & Hybrid Financial/SQL Verification Benchmarks (MiniF2F, PutnamBench, TAT-QA, FinQA, BIRD)
- **[`examples/gsm_symbolic_perturbation_demo.py`](examples/gsm_symbolic_perturbation_demo.py)** · **[`data/reasoning-benchmarks-catalog.csv`](data/reasoning-benchmarks-catalog.csv)** · **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`CITATION.cff`](CITATION.cff)** · **[`LICENSE`](LICENSE)**

---

## Selected Literature on Contamination-Proof Reasoning Benchmarks & Complexity Ceilings

- **[Mirzadeh, I. et al. (Apple ML Research, ICLR 2025) — GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in LLMs](https://arxiv.org/abs/2410.05229)** — Demonstrating sharp accuracy collapse under symbolic variable/clause perturbations.
- **[Merrill, W. & Sabharwal, A. (TACL) — The Expressive Power of Transformers with Chain of Thought](https://arxiv.org/abs/2310.07923)** — Formal circuit-complexity bounds (`TC0` vs. bounded/unbounded scratchpad steps).
- **[Patil, S. et al. (UC Berkeley) — Gorilla & Berkeley Function-Calling Leaderboard (BFCL)](https://gorilla.cs.berkeley.edu/leaderboard.html)** — AST-verified multi-turn and parallel tool-calling evaluation across open and proprietary models.
- **[Formal Complexity Ceilings & Convergence Limits of Pure Autoregressive LLMs](https://www.iunera.com/kraken/neuro-symbolic-ai/general-limitations-of-llms-convergence-and-logic-ceiling/)** — Synthesizing hallucination lower bounds, multi-hop error compounding, and state-tracking ceilings.
- **[Chain-of-Thought & World Models vs. Verifiable Neuro-Symbolic Deduction](https://www.iunera.com/kraken/neuro-symbolic-ai/reasoning-models-cot-and-world-models-vs-neuro-symbolic-ai/)** — Why test-time token sampling requires external formal verifiers on non-memorized reasoning distributions.
- **[Empirical Multi-Step BFCL Tool-Call & Neuro-Symbolic Manifold Evaluation](https://www.iunera.com/kraken/machine-learning-ai/what-a-neuro-symbolic-bfcl-ai-test-revealed-about-the-anthropic-ipo/)** — Comparing raw frontier LLM function-calling against sub-1B local models governed by a symbolic manifold.
- **[Local Neuro-Symbolic Benchmark & Execution Harness (YPipe)](https://ypipe.com/)** — Reproducible local runtime for evaluating multi-step tool chains and formal rule satisfaction on CPU.
