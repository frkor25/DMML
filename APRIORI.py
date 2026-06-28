#!/usr/bin/env python3
"""
Minimal Apriori:
• asks for min-support (absolute count)
• asks for the transactions
• shows:
      Ck (pre-prune)
      Ck (after subset-prune)
      Lk (frequent k-itemsets)

Author: you
"""

from collections import defaultdict
from itertools import combinations
import sys


# ────────────────── helpers ──────────────────
def join_step(prev_L, k):
    """Self-join L_{k-1} ⇒ candidate C_k (no pruning yet)."""
    Ck = set()
    L_list = sorted(prev_L, key=lambda s: sorted(s))
    for i in range(len(L_list)):
        for j in range(i + 1, len(L_list)):
            a, b = sorted(L_list[i]), sorted(L_list[j])
            if a[:k - 2] == b[:k - 2]:
                Ck.add(frozenset(a) | frozenset(b))
            else:
                break
    return Ck


def prune_step(Ck, prev_L, k):
    """Keep c∈Ck iff every (k-1)-subset is in L_{k-1}."""
    return {
        c for c in Ck
        if all(frozenset(sub) in prev_L for sub in combinations(c, k - 1))
    }


def pretty(itemsets):
    """Nicely sorted list of set-strings."""
    return ["{" + ",".join(sorted(s)) + "}" for s in sorted(itemsets, key=lambda x: sorted(x))]


# ────────────────── apriori ──────────────────
def apriori(txs, minsup):
    # L1
    one_counts = defaultdict(int)
    for t in txs:
        for item in t:
            one_counts[item] += 1
    L = {1: {frozenset([i]) for i, c in one_counts.items() if c >= minsup}}

    k = 2
    while L.get(k - 1):
        Ck = join_step(L[k - 1], k)
        print(f"\nC{k}  pre-prune :", pretty(Ck))

        Ck_pruned = prune_step(Ck, L[k - 1], k)
        print(f"C{k}  pruned    :", pretty(Ck_pruned) or "(none)")

        # count support
        counts = defaultdict(int)
        for t in txs:
            for c in Ck_pruned:
                if c.issubset(t):
                    counts[c] += 1
        Lk = {c for c, cnt in counts.items() if cnt >= minsup}
        print(f"L{k} (frequent) :", pretty(Lk) or "(none)")

        if not Lk:
            break
        L[k] = Lk
        k += 1
    return L


# ────────────────── main ──────────────────
def main():
    try:
        minsup = int(input("Min support (absolute): ").strip())
        n = int(input("Number of transactions : ").strip())
    except ValueError:
        sys.exit("Need integer inputs for support and count.")

    txs = []
    print("Enter each basket (items space/comma-separated):")
    for i in range(1, n + 1):
        row = input(f"  T{i}: ").replace(",", " ").split()
        if not row:
            sys.exit("Empty basket—aborting.")
        txs.append(set(row))

    print("\nRunning Apriori …")
    apriori(txs, minsup)


if __name__ == "__main__":
    main()
