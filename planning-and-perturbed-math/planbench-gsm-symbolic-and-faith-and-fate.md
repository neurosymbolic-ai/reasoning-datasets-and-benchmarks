# Automated `PDDL` Planning & Symbolic Math Perturbation Benchmarks (`PlanBench`, `Mystery Blocksworld`, `GSM-Symbolic`, `Faith and Fate`, `LiveCodeBench`)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Master CSV (`29` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

This category contains the landmark benchmarks proving that **chain-of-thought fluency is not equivalent to algorithmic state search**: masking English predicate names (`Mystery Blocksworld`) or appending a single causally irrelevant sentence (`GSM-Symbolic NoOp`) collapses standalone frontier LLM accuracy by `40–95%`.

---

## 1. Benchmark Specifications & Failure Modes

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[PlanBench (Kambhampati / ASU Yochan)](https://github.com/karthikv792/LLMs-Planning)** | `IPC Blocksworld, Logistics & Depots PDDL suites` | Plan generation, cost optimality, replanning, plan verification & execution simulation | Standalone LLMs hallucinate illegal action preconditions without an external PDDL planner/verifier | `MIT` |
| **[Mystery Blocksworld (Obfuscated PDDL)](https://github.com/karthikv792/LLMs-Planning)** | `Isomorphic Blocksworld PDDL with masked predicate names` | Exact STRIPS state-space planning with English domain cues removed | Collapses near 0–5% accuracy, proving pure LLMs rely on lexical domain familiarity rather than symbolic search | `MIT` |
| **[GSM-Symbolic (Apple AIML, ICLR 2025)](https://github.com/apple-aiml-research/ml-gsm-symbolic)** | `5,000+ symbolic math instantiations + GSM-NoOp` | Parameterized GSM8K templates + causally irrelevant numeric ('NoOp') clauses | High variance across variable renamings and up to 65% accuracy collapse when a single NoOp clause is appended | `Apple ASCL (MIT base)` |
| **[Faith and Fate (Dziri et al., NeurIPS 2023)](https://github.com/nouhadziri/faith-and-fate)** | `Controlled width/depth multiplication, logic grid & DP graphs` | Systematic scaling of compositional computation-graph width and depth | Exponential accuracy decay p^k as computation-graph depth exceeds pre-trained subgraph memorization | `MIT` |
| **[LiveCodeBench](https://livecodebench.github.io/)** | `Continuously timestamped LeetCode, AtCoder & Codeforces tasks` | Contamination-audited code synthesis, self-repair, test-output prediction & execution | Exposes sharp generalization drop on post-cutoff algorithmic invariants without execution-guided repair | `MIT` |

---

## 2. Neuro-Symbolic Verification Patterns That Restore Invariance

- **LLM-Modulo Planning (`PlanBench` & `Mystery Blocksworld`):** In Kambhampati's **LLM-Modulo** loop ([`llm-modulo-framework.md`](https://github.com/neurosymbolic-ai/frameworks-and-architectures/blob/main/formal-laws/llm-modulo-framework.md)), the LLM translates user goals into candidate `PDDL` specifications or heuristic guesses, while classical planners (`Fast Downward`) and `VAL` validators verify every action precondition—staying invariant whether predicates are named `stack(blockA, blockB)` or `province(attackA, harmonyB)`.
- **Typed Quantity-Role Grounding (`GSM-Symbolic NoOp`):** Run [`examples/gsm_symbolic_perturbation_demo.py`](../examples/gsm_symbolic_perturbation_demo.py) in this repository to see how typed entity-unit symbolization ([`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)) filters non-mutating `ATTRIBUTE_NOOP` clauses (`"5 kiwis were smaller than average"`) before host arithmetic, eliminating `NoOp` accuracy collapse on commodity local hardware ([`world-ai-observatory/cpu-and-npu-edge-ai`](https://github.com/world-ai-observatory/cpu-and-npu-edge-ai)).
- **Subgraph Decomposition (`Faith and Fate` & `LiveCodeBench`):** Offloading arithmetic, dynamic programming, and constraint checks from $p^k$ multi-hop token chains into exact Python/SMT sub-calls keeps step reliability at $p = 1.0$ across arbitrary horizon depths.
