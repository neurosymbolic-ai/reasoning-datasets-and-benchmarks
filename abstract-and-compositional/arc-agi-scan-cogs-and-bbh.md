# Abstract Reasoning & Compositional Generalization Benchmarks (`ARC-AGI`, `SCAN`, `COGS`, `BBH`, `Bongard-LOGO`)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Master CSV (`29` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

These five benchmark suites isolate **fluid compositional generalization** and **sequential state tracking** from pre-trained domain trivia—testing whether a system can induce an explicit transformation rule from a handful of examples or track non-abelian permutations beyond constant Transformer circuit depth (`TC0`).

---

## 1. Benchmark Specifications & Failure Modes

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[ARC-AGI-1 & ARC-AGI-2](https://arcprize.org/)** | `800 (v1) + 1,000+ (v2) novel visual grids` | Few-shot 2D grid transformation & rule synthesis | Pre-trained skill memorization collapses on unseen compositional transformations without test-time program search | `Apache-2.0` |
| **[SCAN (Lake & Baroni)](https://github.com/brendenlake/SCAN)** | `20,910 command-action pairs` | Compositional navigation instruction transduction | Fails length generalization & primitive-recombination splits ('jump twice' unseen compositions) | `Open Academic` |
| **[COGS (Kim & Linzen)](https://github.com/najoungkim/COGS)** | `24,155 train / 21,000 OOD generalization` | NL sentence -> lambda-calculus semantic logical form | Breaks on deeper CP/PP recursion depth & subject-to-object structural role swaps | `MIT` |
| **[BIG-Bench Hard (BBH — Algorithmic)](https://github.com/suzgunmirac/BIG-Bench-Hard)** | `23 hard multi-step tasks (6,511 examples)` | Boolean expressions, Dyck parentheses & tracking shuffled objects | TC0 state-tracking drift past 5–7 sequential swaps without external symbolic state memory | `Apache-2.0 / MIT` |
| **[Bongard-LOGO](https://github.com/NVlabs/Bongard-LOGO)** | `12,000 procedural concept tasks` | 6 positive vs 6 negative shapes -> symbolic concept rule | Confuses superficial pixel/stroke similarity with exact topological & program invariants | `MIT` |

---

## 2. Why Pure Autoregressive Forward Passes Break (and How Neuro-Symbolic Harnesses Win)

1. **`TC0` State-Tracking Ceiling (`BBH` Tracking Shuffled Objects & Dyck Languages):**
   - A fixed-depth Transformer without external recurrence or scratchpad state lies in uniform `TC0` (`Merrill & Sabharwal`, [`cap-theorem-and-tc0-ceiling.md`](https://github.com/neurosymbolic-ai/frameworks-and-architectures/blob/main/formal-laws/cap-theorem-and-tc0-ceiling.md); see also [convergence & logic ceilings of pure LLMs](https://www.iunera.com/kraken/neuro-symbolic-ai/general-limitations-of-llms-convergence-and-logic-ceiling/)). Tracking $S_5$ permutation swaps (`tracking_shuffled_objects`) is `NC1`-complete, causing token-only accuracy to degrade sharply past 5–7 swaps unless state transitions are delegated to an explicit symbolic state dictionary or Prolog/Datalog engine.
2. **Test-Time Program Search vs. Static Memorization (`ARC-AGI-1/2` & `Bongard-LOGO`):**
   - Top `ARC-AGI` entries synthesize candidate DSL / Python grid programs via neural priors and execute/prune them deterministically against the input-output demonstration pairs (`Kautz Type 2/Type 6` solver-guided search; compare [CoT & world models vs. neuro-symbolic deduction](https://www.iunera.com/kraken/neuro-symbolic-ai/reasoning-models-cot-and-world-models-vs-neuro-symbolic-ai/)).
3. **Systematic Productivity (`SCAN` & `COGS`):**
   - Pairing neural semantic parsers ([`symbolizers`](https://github.com/neurosymbolic-ai/symbolizers)) with grammar-constrained compositional rules guarantees exact structural generalization across unseen recursion depths.
