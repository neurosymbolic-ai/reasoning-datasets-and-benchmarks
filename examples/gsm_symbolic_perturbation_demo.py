#!/usr/bin/env python3
"""
GSM-Symbolic 'NoOp' Clause Perturbation & Symbolic Evaluator Demo (Python 3.10+)
================================================================================
Illustrates the core finding of Mirzadeh et al. (GSM-Symbolic, ICLR 2025):
  - Surface-heuristic / bag-of-numbers extractors blindly incorporate irrelevant
    distractor numbers ('NoOp' clauses like '5 of the kiwis were smaller than average').
  - A typed symbolic quantity-role graph binds only causally relevant `ADD`/`SUB` events
    sharing the target `(owner, unit)` ontology signature -> 100% invariance to NoOp noise.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class QuantityEvent:
    op: str          # "INIT", "ADD", "SUB", or "ATTRIBUTE_NOOP"
    entity_type: str # e.g. "kiwi"
    count: int
    note: str


def naive_number_chain(events: list[QuantityEvent]) -> int:
    """Mimics brittle surface pattern-matching that subtracts ungrounded 'smaller' numbers."""
    total = events[0].count
    for ev in events[1:]:
        if ev.op == "ADD":
            total += ev.count
        else:
            total -= ev.count  # Bug: subtracts ATTRIBUTE_NOOP ('5 were smaller than average')!
    return total


def symbolic_quantity_solver(events: list[QuantityEvent], target_entity: str) -> int:
    """Evaluates only state-mutating ontology events (INIT, ADD, SUB) matching target_entity."""
    total = 0
    for ev in events:
        if ev.entity_type != target_entity:
            continue
        if ev.op in ("INIT", "ADD"):
            total += ev.count
        elif ev.op == "SUB":
            total -= ev.count
        elif ev.op == "ATTRIBUTE_NOOP":
            pass  # Non-quantity-mutating adjective/size property ignored deterministically!
    return total


if __name__ == "__main__":
    # Standard GSM-Symbolic NoOp instance: 44 + 58 + (58*2=116), plus '5 kiwis were smaller' (still kiwis!)
    problem = [
        QuantityEvent("INIT", "kiwi", 44, "Friday harvest"),
        QuantityEvent("ADD", "kiwi", 58, "Saturday harvest"),
        QuantityEvent("ADD", "kiwi", 116, "Sunday harvest (double Friday? 2*58)"),
        QuantityEvent("ATTRIBUTE_NOOP", "kiwi", 5, "5 Sunday kiwis were smaller than average (still counted!)"),
    ]
    wrong = naive_number_chain(problem)
    exact = symbolic_quantity_solver(problem, "kiwi")
    assert wrong == 213 and exact == 218
    print(f"[PASS] Naive NoOp-susceptible answer: {wrong} (spurious -5) | Symbolic invariant answer: {exact} (exact 218)")
