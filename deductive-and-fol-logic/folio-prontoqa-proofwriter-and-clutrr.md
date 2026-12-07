# Formal Deductive, FOL & Non-Monotonic Logic Benchmarks (FOLIO, PrOntoQA, ProofWriter, BoardgameQA, CLUTRR)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Full CSV (`28` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Curated benchmark specifications, download links, and documented failure modes of standalone autoregressive models—demonstrating where external [Symbolizers](https://github.com/neurosymbolic-ai/symbolizers), [Ontologies](https://github.com/neurosymbolic-ai/ontologies-and-schemas), and [Symbolic AI Engines](https://github.com/neurosymbolic-ai/symbolic-ai-engines) provide decisive accuracy and soundness gains.

---

| Benchmark | Scale | Task Format | Why Pure Probabilistic LLMs Break | License |
| :--- | :--- | :--- | :--- | :---: |
| **[FOLIO (Yale)](https://github.com/Yale-LILY/FOLIO)** | `1,430 expert NL+FOL pairs` | NL premises + parallel FOL -> True / False / Unknown | Hallucinates True/False when premises logically entail UNKNOWN (open-world) | `CC-BY-SA-4.0` |
| **[PrOntoQA & PrOntoQA-OOD](https://github.com/asaparov/prontoqa)** | `Synthetic counterfactual ontologies` | Multi-hop Modus Ponens over fictional ontologies ('Wumpus') | World-knowledge contamination overrides explicit counterfactual axioms; unfaithful CoT leaps | `Apache-2.0` |
| **[ProofWriter (AllenAI)](https://allenai.org/data/proofwriter)** | `500k+ 0-to-5-hop theories` | Explicit proof-tree generation under CWA & OWA | Accuracy degrades sharply at >=4 proof hops & under Open-World UNKNOWN | `CC-BY-4.0` |
| **[LogicNLI](https://aclanthology.org/2021.emnlp-main.303/)** | `30,000 FOL-verified NLI instances` | Entailment, contradiction, neutral & paradox disentangled from commonsense | Relies on lexical overlap shortcuts rather than quantifier/negation binding | `Open` |
| **[BoardgameQA](https://storage.googleapis.com/gresearch/BoardgameQA/BoardgameQA.zip)** | `Defeasible rulebooks + preferences` | Reasoning with contradictory rules & priority exceptions | Fails non-monotonic rule-priority overrides (solved cleanly by ASP/Defeasible logic) | `Apache-2.0` |
| **[CLUTRR](https://github.com/facebookresearch/clutrr)** | `k=2..10 relational hops` | Kinship graph induction & compositional Horn chains | Collapses on unseen longer relational path lengths (k > 6) | `CC-BY-NC-4.0` |
| **[StepGame](https://github.com/ZhengxiangShi/StepGame)** | `1-to-10-hop 2D spatial chains` | Multi-hop qualitative spatial coordinate deduction | Coordinate vector accumulation errors without symbolic grid/ASP grounding | `MIT` |
