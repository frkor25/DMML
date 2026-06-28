#!/usr/bin/env python3
"""
Apriori – regel-pruning-assistent

Givet én regel, hvis konfidens er under tærsklen, afgør programmet hvilke
kandidater der kan kasseres (prunes) uden yderligere beregning.

    En kandidat (X' ⇒ Y') kan prunes hvis

    1)  X ∪ Y  =  X' ∪ Y'     (den stammer fra samme hyppige item-set)
    2)  Y  ⊂  Y'              (højresiden er en *rigtig* overmængde af den fejlede RHS)

Alle andre kandidater skal bevares til egentlig konfidens-udregning.
"""

import re
from typing import List, Set, Tuple


# ---------------------------------------------------------------------------
# Hjælpe-funktioner
# ---------------------------------------------------------------------------
def parse_rule(rule_str: str) -> Tuple[Set[str], Set[str]]:
    """Konvertér 'A,B,C => D,E' eller 'A B C => D E' til to Python-sets."""
    if "=>" not in rule_str:
        raise ValueError("Reglen skal indeholde '=>'")
    lhs_str, rhs_str = rule_str.split("=>", maxsplit=1)
    lhs = {item for item in re.split(r"[\s,]+", lhs_str.strip()) if item}
    rhs = {item for item in re.split(r"[\s,]+", rhs_str.strip()) if item}
    if not lhs or not rhs:
        raise ValueError("Både venstre og højre side skal have mindst ét item")
    return lhs, rhs


def should_prune(
    base_lhs: Set[str],
    base_rhs: Set[str],
    cand_lhs: Set[str],
    cand_rhs: Set[str],
) -> bool:
    """Returnerer True hvis kandidaten kan prunes sikkert."""
    same_itemset = (base_lhs | base_rhs) == (cand_lhs | cand_rhs)
    rhs_proper_superset = base_rhs < cand_rhs  # strikt ⊂
    return same_itemset and rhs_proper_superset


def fmt_side(side: Set[str]) -> str:
    """Formater en side af reglen som (komma-separeret, sorteret)."""
    return ",".join(sorted(side))


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def read_candidate_rules() -> List[str]:
    print("\nIndtast kandidat-regler (samme format).")
    print("Tom linje afslutter.")
    rules: List[str] = []
    while True:
        line = input().strip()
        if not line:
            break
        rules.append(line)
    return rules


def main() -> None:
    print("Apriori – regel-pruning\n")
    base_rule_str = input("Indtast reglen med lav konfidens (fx A,B,C => D): ").strip()
    base_lhs, base_rhs = parse_rule(base_rule_str)

    candidates = read_candidate_rules()

    print("\n🧾 Resultat:")
    for cand_str in candidates:
        cand_lhs, cand_rhs = parse_rule(cand_str)
        verdict = (
            "✅ PRUNE"
            if should_prune(base_lhs, base_rhs, cand_lhs, cand_rhs)
            else "❌ KEEP "
        )
        print(f"{verdict}: ({fmt_side(cand_lhs)}) ⇒ ({fmt_side(cand_rhs)})")


if __name__ == "__main__":
    main()
