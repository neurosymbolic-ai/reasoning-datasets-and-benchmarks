# Deterministic Tool Calling, Policy Compliance & Belief Revision Benchmarks (BFCL V4, tau-bench, AGM-Bench, ToolSandbox)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Full CSV (`28` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Curated benchmark specifications, download links, and documented failure modes of standalone autoregressive models—demonstrating where external [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers), [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas), and [Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) provide decisive accuracy and soundness gains.

---

| Benchmark | Scale | Task Format | Why Pure Probabilistic LLMs Break | License |
| :--- | :--- | :--- | :--- | :---: |
| **[UC Berkeley BFCL V4](https://gorilla.cs.berkeley.edu/leaderboard.html)** | `3,829 AST, multi-turn & distractor tests` | Live/multi-turn function calling, missing params, irrelevance abstention | Drops required parameters, calls distractor APIs, or hallucinates args instead of abstaining | `Apache-2.0` |
| **[tau-bench (Sierra)](https://github.com/sierra-research/tau-bench)** | `Multi-turn retail & airline DB policies` | Stateful tool execution under strict written company policy rules | pass^8 reliability drops below 25–40% as LLMs violate refund/booking policy invariants | `MIT` |
| **[AGM-Bench (ICLR 2026)](https://openreview.net/)** | `Single & iterated belief updates` | AGM Contraction, Revision, Inclusion & Preservation tests | Violates Inclusion/Preservation & retains retracted 'Zombie' conclusions in context | `Open` |
| **[ToolSandbox (Apple)](https://github.com/apple/ToolSandbox)** | `Stateful Python execution milestones` | Implicit state dependencies & insufficient-information traps | Executes mutating tools before checking state preconditions | `AML / Open` |
