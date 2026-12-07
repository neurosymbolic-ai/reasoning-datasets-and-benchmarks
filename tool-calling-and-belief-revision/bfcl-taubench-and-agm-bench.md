# Stateful Tool Calling, Policy Invariants & `AGM` Belief Revision Benchmarks (`BFCL V4`, `tau-bench`, `AGM-Bench`, `ToolSandbox`)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Master CSV (`29` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Production enterprise agents rarely fail because they cannot format JSON; they fail because they **invoke tools when they should abstain, omit implicit state preconditions across turns, violate written business policies under user pressure (`tau-bench`), or retain retracted 'zombie facts' in context (`AGM-Bench`)**.

---

## 1. Benchmark Specifications & Failure Modes

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[UC Berkeley BFCL V4](https://gorilla.cs.berkeley.edu/leaderboard.html)** | `3,829 AST, live, multi-turn & irrelevance tests` | Single/parallel/multi-turn function calling, missing parameters & irrelevance abstention | Invokes distractor tools on irrelevant prompts or executes calls with missing required state preconditions | `Apache-2.0` |
| **[tau-bench (Sierra Research)](https://github.com/sierra-research/tau-bench)** | `Multi-turn retail & airline DB policy episodes` | Stateful tool execution under written company policy invariants & simulated users | pass^8 consistency drops below 25–40% as models violate refund/booking policy preconditions | `MIT` |
| **[AGM-Bench (OpenReview)](https://openreview.net/forum?id=2s1BujG84C)** | `2,400 single & iterated belief-revision scenarios` | Operationalizes 6 classical AGM postulates + Darwiche–Pearl iterated revision axioms | Violates Inclusion & Preservation: exhibits belief inertia ('zombie facts') and collateral deletion on iterated updates | `Open Academic` |
| **[ToolSandbox (Apple AIML)](https://github.com/apple-aiml-research/ToolSandbox)** | `Stateful Python execution & milestone DAGs` | Implicit tool state dependencies, world-state mutations & insufficient-information traps | Executes mutating tools prematurely instead of discovering missing preconditions or abstaining | `Apple ASCL` |

---

## 2. Empirical Insights From Neuro-Symbolic Tool-Call & Belief-Revision Harnesses

1. **`BFCL V4` Precondition Gating vs. Raw Parameter Scaling (`3,829` Test Cases):**
   - On [`BFCL V4`](https://gorilla.cs.berkeley.edu/leaderboard.html), pairing a compact `0.8B` local CPU model (`Qwen3.5-0.8B`) with an external Datalog precondition guard ([`ypipe-manifold-platform.md`](https://github.com/neurosymbolic-ai/frameworks-and-architectures/blob/main/jvm-and-enterprise-java/ypipe-manifold-platform.md); detailed breakdown in [empirical neuro-symbolic BFCL analysis](https://www.iunera.com/kraken/machine-learning-ai/what-a-neuro-symbolic-bfcl-ai-test-revealed-about-the-anthropic-ipo/) and [sub-1B CPU enterprise reasoning benchmarks](https://www.iunera.com/kraken/machine-learning-ai/rethink-local-ai-intel-core-800m-ypipe-manifold-engine-enterprise-reasoning/)) lifted **overall executed practical accuracy to `38.22%`** and **`Live Irrelevance` abstention to `62.97%`** (vs. `31.90%` and `40.38%` for standalone `Llama-3.3-70B-Instruct`) while reducing `Missing Required Parameter` execution faults to `0.0%`.
   - **Transparent Multi-Turn Frontier:** At the same time, small `0.8B` proposers still trail `8B–70B` models on `BFCL V4` `MultiTurn` recovery (`13.3%` vs. `21.50%`–`47.87%`), highlighting why multi-turn state tracking (`ToolSandbox`, `tau-bench`) benefits from explicit `GOAP` / `PDDL` planners and deterministic policy airlocks ([`mcp-and-agent-security`](https://github.com/neurosymbolic-ai/mcp-and-agent-security)).
2. **Rational Belief Contraction (`AGM-Bench`, `2,400` Scenarios):**
   - Appending *"Correction: ignore the earlier permission"* to an LLM prompt leaves derived conclusions intact in the attention KV-cache (*belief inertia*). Maintaining an explicit justification DAG (`Drools` `insertLogical` JTMS or `AGM` Truth Maintenance in [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)) deterministically retracts downstream inferences while preserving unrelated facts (*Inclusion* & *Preservation*).
