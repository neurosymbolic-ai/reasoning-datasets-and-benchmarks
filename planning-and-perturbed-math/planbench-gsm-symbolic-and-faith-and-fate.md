# Automated PDDL Planning & Symbolic Math Perturbation Benchmarks (PlanBench, Mystery Blocksworld, GSM-Symbolic)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Full CSV (`28` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Curated benchmark specifications, download links, and documented failure modes of standalone autoregressive models—demonstrating where external [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers), [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas), and [Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) provide decisive accuracy and soundness gains.

---

| Benchmark | Scale | Task Format | Why Pure Probabilistic LLMs Break | License |
| :--- | :--- | :--- | :--- | :---: |
| **[PlanBench (Kambhampati / Yochan)](https://github.com/karthikv792/LLMs-Planning)** | `IPC Blocksworld, Logistics & Mystery` | Plan generation, optimality, replanning & verification | Standalone LLMs hallucinate illegal precondition transitions (collapses to <5% on Mystery Blocksworld) | `MIT` |
| **[Mystery Blocksworld](https://github.com/karthikv792/LLMs-Planning)** | `Isomorphic PDDL with randomized names` | Exact same STRIPS logic with English nouns masked | Proves LLMs rely on surface word memorization rather than symbolic state-space search | `MIT` |
| **[GSM-Symbolic (Apple)](https://github.com/apple/ml-gsm-symbolic)** | `5,000+ symbolic math instantiations + NoOp` | Parameterized GSM8K templates + irrelevant NoOp clauses | Up to 65% accuracy drop when a single irrelevant numeric sentence ('NoOp') is added! | `MIT` |
| **[Faith and Fate (Dziri et al.)](https://github.com/nouhadziri/faith-and-fate)** | `Multi-digit multiplication, logic grid & DP` | Scaling reasoning graph width & depth systematically | Exponential accuracy decay p^k as computation-graph depth exceeds training distribution | `MIT` |
| **[LiveCodeBench](https://livecodebench.github.io/)** | `Continuously updated LeetCode/AtCoder/Codeforces` | Contamination-free algorithmic synthesis, repair & execution | Exposes huge gap between memorized pre-cutoff code and novel algorithmic invariants | `MIT` |
