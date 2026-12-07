# Formal Deductive, First-Order & Non-Monotonic Logic Benchmarks (`FOLIO`, `PrOntoQA`, `ProofWriter`, `BoardgameQA`, `CLUTRR`, `StepGame`)

[← `Reasoning Datasets & Benchmarks` Master List](../README.md) · [📊 Master CSV (`29` Benchmarks)](../data/reasoning-benchmarks-catalog.csv) · [🔎 `Symbolizers`](https://github.com/neurosymbolic-ai/symbolizers) · [⚙️ `Symbolic Engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines) · [🧩 `Frameworks & Architectures`](https://github.com/neurosymbolic-ai/frameworks-and-architectures)

Natural-language deduction benchmarks test whether a system respects **open-world epistemic uncertainty (`UNKNOWN`)**, **counterfactual ontological axioms**, **non-monotonic rule priorities**, and **long-horizon relational chains ($k > 6$)** without falling back on pre-trained Wikipedia associations.

---

## 1. Benchmark Specifications & Failure Modes

| Benchmark | Scale | Task Format | Pure-LLM Failure Mode | License |
| :--- | :--- | :--- | :--- | :---: |
| **[FOLIO (Yale LILY)](https://github.com/Yale-LILY/FOLIO)** | `1,430 expert-written NL + FOL pairs` | NL premises + parallel FOL -> True / False / Unknown | Hallucinates True/False when open-world premises logically entail only UNKNOWN | `CC-BY-SA-4.0` |
| **[PrOntoQA & PrOntoQA-OOD](https://github.com/asaparov/prontoqa)** | `Synthetic counterfactual deduction ontologies` | Multi-hop Modus Ponens & proof-step generation over fictional ('Wumpus') ontologies | Pre-trained world-knowledge priors override counterfactual axioms; unfaithful CoT proof leaps | `Apache-2.0` |
| **[ProofWriter (AllenAI)](https://allenai.org/data/proofwriter)** | `500,000+ 0-to-5-hop rule theories` | Explicit proof-tree generation under Closed-World (CWA) & Open-World (OWA) semantics | Accuracy degrades sharply at >=4 proof hops and under Open-World UNKNOWN entailment | `CC-BY-4.0` |
| **[LogicNLI (EMNLP 2021)](https://aclanthology.org/2021.emnlp-main.303/)** | `30,000+ FOL-verified NLI instances` | Entailment, contradiction, neutral & paradox disentangled from commonsense | Relies on lexical-overlap shortcuts rather than nested quantifier and negation binding | `CC-BY-4.0` |
| **[BoardgameQA (Google Research)](https://storage.googleapis.com/gresearch/BoardgameQA/BoardgameQA.zip)** | `Defeasible rulebooks + rule-priority preferences` | Multi-hop deduction under contradictory rules, missing facts & priority exceptions | Fails non-monotonic rule-priority overrides (solved cleanly by ASP / defeasible logic) | `Apache-2.0` |
| **[CLUTRR (Meta AI)](https://github.com/facebookresearch/clutrr)** | `k=2..10 relational kinship hops` | Inductive Horn-clause rule composition over family/kinship stories | Systematic accuracy collapse on unseen longer relational path lengths (k > 6) | `CC-BY-NC-4.0` |
| **[StepGame (AAAI 2022)](https://github.com/ShiZhengyan/StepGame)** | `1-to-10-hop 2D spatial chains + distractor noise` | Multi-hop qualitative & coordinate spatial deduction from prose | 2D offset accumulation errors and distractor confusion without symbolic grid/ASP grounding | `MIT` |

---

## 2. Mapping Each Logic Failure Mode to the Right Symbolic Engine

- **Open-World `UNKNOWN` Entailment (`FOLIO` & `ProofWriter` OWA):** Standard binary prompts coerce LLMs into guessing `True` or `False` when facts are under-determined. Translating NL premises via semantic symbolizers ([`nl-to-fol-datalog-and-sparql-parsers.md`](https://github.com/neurosymbolic-ai/symbolizers/blob/main/semantic-parsers-and-grammars/nl-to-fol-datalog-and-sparql-parsers.md)) into `Z3` (`SAT` of both $\phi$ and $\neg\phi \implies \text{UNKNOWN}$) or 3-valued `Kleene K3` / `IBM LNN` `[L, U]` bounds eliminates open-world hallucination.
- **Defeasible Priorities & Exceptions (`BoardgameQA`):** Conflicting rulebooks with explicit priority preferences map directly onto **Answer Set Programming (`Potassco Clingo`)** and defeasible legal ontologies ([`ontologies-and-schemas`](https://github.com/neurosymbolic-ai/ontologies-and-schemas)).
- **Deep Relational & Spatial Chains (`CLUTRR` & `StepGame`):** Once neural span extractors ground `(entity_A, relation, entity_B)` facts, semi-naive **Datalog** (`Soufflé`, `Scallop`, `AbcDatalog`; see [`symbolic-ai-engines`](https://github.com/neurosymbolic-ai/symbolic-ai-engines)) computes $k=10..100$ transitive hops in sub-millisecond polynomial time with `0%` hop-depth decay.
