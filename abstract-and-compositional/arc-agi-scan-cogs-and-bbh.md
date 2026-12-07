# Abstract Reasoning & Compositional Generalization Benchmarks (ARC-AGI, SCAN, COGS, BBH, Bongard-LOGO)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Full CSV (`28` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Curated benchmark specifications, download links, and documented failure modes of standalone autoregressive models—demonstrating where external [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers), [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas), and [Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) provide decisive accuracy and soundness gains.

---

| Benchmark | Scale | Task Format | Why Pure Probabilistic LLMs Break | License |
| :--- | :--- | :--- | :--- | :---: |
| **[ARC-AGI-1 & ARC-AGI-2](https://arcprize.org/)** | `1,000+ novel visual grids` | Few-shot 2D grid transformation synthesis | Pre-trained skill memorization collapses on unseen compositional rules without test-time program search | `Apache-2.0` |
| **[SCAN (Lake & Baroni)](https://github.com/brendenlake/SCAN)** | `20,910 command-action pairs` | Compositional navigation instruction transduction | Fails length & primitive-recombination splits ('jump twice' unseen compositions) | `MIT` |
| **[COGS (Kim & Linzen)](https://github.com/najoungkim/COGS)** | `24k train / 21k gen` | NL sentence -> lambda-calculus semantic logical form | Breaks on deeper recursion depth & subject-to-object structural role swaps | `MIT` |
| **[BIG-Bench Hard (BBH — Algorithmic)](https://github.com/suzgunmirac/BIG-Bench-Hard)** | `23 hard multi-step tasks` | Boolean expressions, Dyck parentheses, tracking shuffled objects | State-tracking drift past 5–7 sequential swaps without external state memory | `Apache-2.0` |
| **[Bongard-LOGO](https://github.com/NVlabs/Bongard-LOGO)** | `12,000 procedural concept tasks` | 6 positive vs 6 negative shapes -> symbolic rule | Confuses superficial pixel similarity with exact topological/program invariants | `BSD-3` |
