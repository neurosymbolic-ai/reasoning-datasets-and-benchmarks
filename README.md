# AI Reasoning Datasets & Verification Benchmarks — Where Pure LLMs Break (`30` Open Benchmarks) [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

Static knowledge-recall benchmarks (`MMLU`, unperturbed `GSM8K`) saturate through pre-training memorization while masking structural reasoning failures in production. This repository curates **`30` peer-reviewed, downloadable evaluation suites** across **abstract program synthesis, First-Order Logic, clinical guideline deduction, stateful tool calling, `AGM` belief revision, `PDDL` planning, and `Lean 4` / `SMT` theorem proving** that separate verifiable neuro-symbolic reasoning from surface pattern matching.

> 🤖 **Deep AI Research Synthesis — Pull Requests for Corrections & Additions Welcome:**
> This directory (`30` benchmarks & failure-mode dossiers) was synthesized with **Deep AI Research** against primary papers and open-source benchmark repositories. If you spot an updated dataset split, repository move, license nuance, or missing contamination-free benchmark, please open a **[Pull Request](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks/pulls)** or **[Issue](https://github.com/neurosymbolic-ai/reasoning-datasets-and-benchmarks/issues)** (see [`CONTRIBUTING.md`](CONTRIBUTING.md)).

> **🧭 Quick Navigation:**
> - **📊 Master CSV (`30` Benchmarks):** [`data/reasoning-benchmarks-catalog.csv`](data/reasoning-benchmarks-catalog.csv)
> - **🐍 Runnable `GSM-Symbolic` NoOp Demo:** [`examples/gsm_symbolic_perturbation_demo.py`](examples/gsm_symbolic_perturbation_demo.py) (`python3 examples/gsm_symbolic_perturbation_demo.py`)
> - **🔗 `neurosymbolic-ai` Stack & Companion Directories:** [`open-medical-reasoning`](https://github.com/neurosymbolic-ai/open-medical-reasoning) · [`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas) · [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [`frameworks-and-architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures) · [`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security) · [`world-ai-observatory/cpu-and-npu-edge-ai`](https://github.com/world-ai-observatory/cpu-and-npu-edge-ai)

---

## List 1. Abstract & Compositional Generalization ([Deep-Dive Dossier →](abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[ARC-AGI-1 & ARC-AGI-2](https://arcprize.org/)** | `800 (v1) + 1,000+ (v2) novel visual grids` | Few-shot 2D grid transformation & rule synthesis | Pre-trained skill memorization collapses on unseen compositional transformations without test-time program search | `Apache-2.0` |
| **[SCAN (Lake & Baroni)](https://github.com/brendenlake/SCAN)** | `20,910 command-action pairs` | Compositional navigation instruction transduction | Fails length generalization & primitive-recombination splits ('jump twice' unseen compositions) | `Open Academic` |
| **[COGS (Kim & Linzen)](https://github.com/najoungkim/COGS)** | `24,155 train / 21,000 OOD generalization` | NL sentence -> lambda-calculus semantic logical form | Breaks on deeper CP/PP recursion depth & subject-to-object structural role swaps | `MIT` |
| **[BIG-Bench Hard (BBH — Algorithmic)](https://github.com/suzgunmirac/BIG-Bench-Hard)** | `23 hard multi-step tasks (6,511 examples)` | Boolean expressions, Dyck parentheses & tracking shuffled objects | TC0 state-tracking drift past 5–7 sequential swaps without external symbolic state memory | `Apache-2.0 / MIT` |
| **[Bongard-LOGO](https://github.com/NVlabs/Bongard-LOGO)** | `12,000 procedural concept tasks` | 6 positive vs 6 negative shapes -> symbolic concept rule | Confuses superficial pixel/stroke similarity with exact topological & program invariants | `MIT` |

---

## List 2. Deductive, First-Order & Non-Monotonic Logic ([Deep-Dive Dossier →](deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[FOLIO (Yale LILY)](https://github.com/Yale-LILY/FOLIO)** | `1,430 expert-written NL + FOL pairs` | NL premises + parallel FOL -> True / False / Unknown | Hallucinates True/False when open-world premises logically entail only UNKNOWN | `CC-BY-SA-4.0` |
| **[PrOntoQA & PrOntoQA-OOD](https://github.com/asaparov/prontoqa)** | `Synthetic counterfactual deduction ontologies` | Multi-hop Modus Ponens & proof-step generation over fictional ('Wumpus') ontologies | Pre-trained world-knowledge priors override counterfactual axioms; unfaithful CoT proof leaps | `Apache-2.0` |
| **[ProofWriter (AllenAI)](https://allenai.org/data/proofwriter)** | `500,000+ 0-to-5-hop rule theories` | Explicit proof-tree generation under Closed-World (CWA) & Open-World (OWA) semantics | Accuracy degrades sharply at >=4 proof hops and under Open-World UNKNOWN entailment | `CC-BY-4.0` |
| **[LogicNLI (EMNLP 2021)](https://aclanthology.org/2021.emnlp-main.303/)** | `30,000+ FOL-verified NLI instances` | Entailment, contradiction, neutral & paradox disentangled from commonsense | Relies on lexical-overlap shortcuts rather than nested quantifier and negation binding | `CC-BY-4.0` |
| **[BoardgameQA (Google Research)](https://storage.googleapis.com/gresearch/BoardgameQA/BoardgameQA.zip)** | `Defeasible rulebooks + rule-priority preferences` | Multi-hop deduction under contradictory rules, missing facts & priority exceptions | Fails non-monotonic rule-priority overrides (solved cleanly by ASP / defeasible logic) | `Apache-2.0` |
| **[CLUTRR (Meta AI)](https://github.com/facebookresearch/clutrr)** | `k=2..10 relational kinship hops` | Inductive Horn-clause rule composition over family/kinship stories | Systematic accuracy collapse on unseen longer relational path lengths (k > 6) | `CC-BY-NC-4.0` |
| **[StepGame (AAAI 2022)](https://github.com/ShiZhengyan/StepGame)** | `1-to-10-hop 2D spatial chains + distractor noise` | Multi-hop qualitative & coordinate spatial deduction from prose | 2D offset accumulation errors and distractor confusion without symbolic grid/ASP grounding | `MIT` |
| **[Open Medical Reasoning](https://github.com/neurosymbolic-ai/open-medical-reasoning)** ([Reasoning Hub](https://ypipe.com/reasoning/)) | `Peer-reviewed clinical guidelines (.rules.ypipe + .triples.ypipe)` | Stratified Datalog deduction, half-open `[min, max)` biomarker cutoffs, unit conversion & clinical scoring formulas | Silent numeric boundary drift, skipped exclusion clauses & guessed missing lab values without deterministic rule/MCP verification | `CC-BY-4.0` |

---

## List 3. Stateful Tool Calling & Belief Revision ([Deep-Dive Dossier →](tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[UC Berkeley BFCL V4](https://gorilla.cs.berkeley.edu/leaderboard.html)** | `3,829 AST, live, multi-turn & irrelevance tests` | Single/parallel/multi-turn function calling, missing parameters & irrelevance abstention | Invokes distractor tools on irrelevant prompts or executes calls with missing required state preconditions | `Apache-2.0` |
| **[tau-bench (Sierra Research)](https://github.com/sierra-research/tau-bench)** | `Multi-turn retail & airline DB policy episodes` | Stateful tool execution under written company policy invariants & simulated users | pass^8 consistency drops below 25–40% as models violate refund/booking policy preconditions | `MIT` |
| **[AGM-Bench (OpenReview)](https://openreview.net/forum?id=2s1BujG84C)** | `2,400 single & iterated belief-revision scenarios` | Operationalizes 6 classical AGM postulates + Darwiche–Pearl iterated revision axioms | Violates Inclusion & Preservation: exhibits belief inertia ('zombie facts') and collateral deletion on iterated updates | `Open Academic` |
| **[ToolSandbox (Apple AIML)](https://github.com/apple-aiml-research/ToolSandbox)** | `Stateful Python execution & milestone DAGs` | Implicit tool state dependencies, world-state mutations & insufficient-information traps | Executes mutating tools prematurely instead of discovering missing preconditions or abstaining | `Apple ASCL` |

---

## List 4. Automated `PDDL` Planning & Perturbed Math ([Deep-Dive Dossier →](planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md))

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[PlanBench (Kambhampati / ASU Yochan)](https://github.com/karthikv792/LLMs-Planning)** | `IPC Blocksworld, Logistics & Depots PDDL suites` | Plan generation, cost optimality, replanning, plan verification & execution simulation | Standalone LLMs hallucinate illegal action preconditions without an external PDDL planner/verifier | `MIT` |
| **[Mystery Blocksworld (Obfuscated PDDL)](https://github.com/karthikv792/LLMs-Planning)** | `Isomorphic Blocksworld PDDL with masked predicate names` | Exact STRIPS state-space planning with English domain cues removed | Collapses near 0–5% accuracy, proving pure LLMs rely on lexical domain familiarity rather than symbolic search | `MIT` |
| **[GSM-Symbolic (Apple AIML, ICLR 2025)](https://github.com/apple-aiml-research/ml-gsm-symbolic)** | `5,000+ symbolic math instantiations + GSM-NoOp` | Parameterized GSM8K templates + causally irrelevant numeric ('NoOp') clauses | High variance across variable renamings and up to 65% accuracy collapse when a single NoOp clause is appended | `Apple ASCL (MIT base)` |
| **[Faith and Fate (Dziri et al., NeurIPS 2023)](https://github.com/nouhadziri/faith-and-fate)** | `Controlled width/depth multiplication, logic grid & DP graphs` | Systematic scaling of compositional computation-graph width and depth | Exponential accuracy decay p^k as computation-graph depth exceeds pre-trained subgraph memorization | `MIT` |
| **[LiveCodeBench](https://livecodebench.github.io/)** | `Continuously timestamped LeetCode, AtCoder & Codeforces tasks` | Contamination-audited code synthesis, self-repair, test-output prediction & execution | Exposes sharp generalization drop on post-cutoff algorithmic invariants without execution-guided repair | `MIT` |

---

## List 5. Formal Proofs (`Lean 4` / `SMT`) & Hybrid Tabular / SQL ([Deep-Dive Dossier →](formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md))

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

## Subdirectory Index
- **[`abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md`](abstract-and-compositional/arc-agi-scan-cogs-and-bbh.md)** — Abstract Program Synthesis, Length Generalization & `TC0` State-Tracking Benchmarks (`ARC-AGI`, `SCAN`, `COGS`, `BBH`, `Bongard-LOGO`)
- **[`deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md`](deductive-and-fol-logic/folio-prontoqa-proofwriter-and-clutrr.md)** — Open-World First-Order Logic, Counterfactual Ontologies & Defeasible Rule Benchmarks (`FOLIO`, `PrOntoQA`, `ProofWriter`, `BoardgameQA`, `CLUTRR`, `StepGame`)
- **[`tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md`](tool-calling-and-belief-revision/bfcl-taubench-and-agm-bench.md)** — Multi-Turn Function Calling, Policy Invariants & `AGM` Belief Revision Benchmarks (`BFCL V4`, `tau-bench`, `AGM-Bench`, `ToolSandbox`)
- **[`planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md`](planning-and-perturbed-math/planbench-gsm-symbolic-and-faith-and-fate.md)** — Classical `PDDL` Planning, Obfuscated STRIPS & `NoOp` Perturbed Math (`PlanBench`, `Mystery Blocksworld`, `GSM-Symbolic`, `Faith and Fate`, `LiveCodeBench`)
- **[`formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md`](formal-math-and-tabular/minif2f-putnambench-smtcomp-and-finqa.md)** — Kernel-Checked Theorem Proving & Enterprise Tabular/SQL Verification (`MiniF2F`, `PutnamBench`, `ProofNet`, `SMT-COMP`, `TAT-QA`, `FinQA`, `BIRD-SQL`, `Spider 2.0`)
- **[`examples/gsm_symbolic_perturbation_demo.py`](examples/gsm_symbolic_perturbation_demo.py)** · **[`data/reasoning-benchmarks-catalog.csv`](data/reasoning-benchmarks-catalog.csv)** · **[`CONTRIBUTING.md`](CONTRIBUTING.md)** · **[`CITATION.cff`](CITATION.cff)** · **[`LICENSE`](LICENSE)**

---

## Selected Literature on Contamination-Proof Reasoning Benchmarks & Complexity Ceilings

- **[Mirzadeh, I. et al. (Apple ML Research, ICLR 2025) — GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in LLMs](https://arxiv.org/abs/2410.05229)** — Demonstrating high variance under variable renaming and up to 65% accuracy collapse under NoOp distractor clauses.
- **[Merrill, W. & Sabharwal, A. (TACL / arXiv:2310.07923) — The Expressive Power of Transformers with Chain of Thought](https://arxiv.org/abs/2310.07923)** — Formal circuit-complexity bounds contrasting constant-depth TC0 forward passes against bounded and unbounded scratchpad steps.
- **[Patil, S. et al. (UC Berkeley) — Gorilla & Berkeley Function-Calling Leaderboard (BFCL V4)](https://gorilla.cs.berkeley.edu/leaderboard.html)** — AST- and state-verified single-turn, parallel, live-irrelevance, and multi-turn tool-calling benchmark suite.
- **[Kambhampati, S. et al. (ICML 2024, arXiv:2402.01817) — LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks](https://arxiv.org/abs/2402.01817)** — PlanBench & Mystery Blocksworld evidence motivating external symbolic verifiers around neural proposal generators.
- **[Frey, T. (arXiv:2612.11826) — Orthogonal Scaling in Agentic AI: 0.8B CPU SLM + Symbolic Verification vs. 70B–671B Baselines on BFCL V4](https://arxiv.org/abs/2612.11826)** — Controlled BFCL V4 study (`11` suites, `3,829` cases) contrasting pure parameter scaling against external symbolic precondition verification on Live Irrelevance abstention.
- **[Formal Complexity Ceilings & Convergence Limits of Pure Autoregressive LLMs](https://www.iunera.com/kraken/neuro-symbolic-ai/general-limitations-of-llms-convergence-and-logic-ceiling/)** — Synthesizing hallucination lower bounds, multi-hop p^k error compounding, and TC0 state-tracking ceilings.
- **[Chain-of-Thought & World Models vs. Verifiable Neuro-Symbolic Deduction](https://www.iunera.com/kraken/neuro-symbolic-ai/reasoning-models-cot-and-world-models-vs-neuro-symbolic-ai/)** — Why test-time CoT token sampling still requires deterministic formal verifiers on out-of-distribution reasoning tasks.
- **[Empirical Multi-Step BFCL V4 Tool-Call & Neuro-Symbolic Manifold Evaluation](https://www.iunera.com/kraken/machine-learning-ai/what-a-neuro-symbolic-bfcl-ai-test-revealed-about-the-anthropic-ipo/)** — Benchmark breakdown comparing raw LLM function-calling against sub-1B local models gated by neuro-symbolic precondition guards.
- **[Local Neuro-Symbolic Benchmark & CPU Execution Harness Reference (YPipe)](https://ypipe.com/)** — Local-first JVM + native runtime for evaluating multi-step tool chains, ONNX symbolizers, [verified clinical & domain KnowledgeModules (`ypipe.com/reasoning`)](https://ypipe.com/reasoning/), and [deterministic MCP verification (`ypipe.com/mcp`)](https://ypipe.com/mcp/) on CPU.
