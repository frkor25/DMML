#!/usr/bin/env python3
"""
Finds Closed and Maximal Frequent Itemsets:
• asks for min-support (absolute count)
• asks for the transactions
• shows the Apriori process (Ck, Lk)
• shows the final Closed and Maximal frequent itemsets

Author: Gemini
"""

from collections import defaultdict
from itertools import combinations
import sys


# ────────────────── helpers ──────────────────
def join_step(prev_L, k):
    """Self-join L_{k-1} to create candidate C_k."""
    Ck = set()
    # Sort L_{k-1} to efficiently find pairs with the same prefix
    L_list = sorted([tuple(sorted(s)) for s in prev_L])
    for i in range(len(L_list)):
        for j in range(i + 1, len(L_list)):
            a, b = L_list[i], L_list[j]
            if a[:k - 2] == b[:k - 2]:
                # Items are sorted, so the union will have k elements
                Ck.add(frozenset(a) | frozenset(b))
            else:
                # Due to the sort order, no more pairs with this prefix will be found
                break
    return Ck


def prune_step(Ck, prev_L, k):
    """Keep c∈Ck iff every (k-1)-subset of c is in L_{k-1}."""
    return {
        c for c in Ck
        if all(frozenset(sub) in prev_L for sub in combinations(c, k - 1))
    }


def pretty(itemsets):
    """Returns a nicely sorted list of set-strings for printing."""
    if not itemsets:
        return "(none)"
    # Sort each itemset internally, then sort the list of itemsets
    return sorted(["{" + ",".join(sorted(s)) + "}" for s in itemsets])


# ────────────────── algorithms ──────────────────
def get_all_frequent(txs, minsup):
    """
    Runs the Apriori algorithm to find all frequent itemsets and their supports.
    """
    # This dictionary will store all frequent itemsets from all levels (L1, L2, ...)
    # Format: {frozenset: support_count}
    all_frequent_with_counts = {}

    # --- L1 ---
    one_counts = defaultdict(int)
    for t in txs:
        for item in t:
            one_counts[item] += 1

    L1 = {frozenset([i]) for i, c in one_counts.items() if c >= minsup}
    print(f"\nL1 (frequent) : {pretty(L1)}")

    # Add L1 itemsets and their counts to our main dictionary
    for itemset in L1:
        all_frequent_with_counts[itemset] = one_counts[list(itemset)[0]]

    # --- L_k for k > 1 ---
    L_prev = L1
    k = 2
    while L_prev:
        # Generate candidates
        Ck = join_step(L_prev, k)
        print(f"\nC{k}  pre-prune : {pretty(Ck)}")

        # Prune candidates
        Ck_pruned = prune_step(Ck, L_prev, k)
        print(f"C{k}  pruned    : {pretty(Ck_pruned)}")

        # Count support for pruned candidates
        counts = defaultdict(int)
        for t in txs:
            for c in Ck_pruned:
                if c.issubset(t):
                    counts[c] += 1

        # Determine Lk
        Lk = {c for c, cnt in counts.items() if cnt >= minsup}
        print(f"L{k} (frequent) : {pretty(Lk)}")

        if not Lk:
            break

        # Add Lk and its counts to our main dictionary
        for itemset in Lk:
            all_frequent_with_counts[itemset] = counts[itemset]
        
        L_prev = Lk
        k += 1

    return all_frequent_with_counts


def find_closed_frequent(all_frequent):
    """
    An itemset is closed if none of its immediate supersets
    have the exact same support count.
    """
    closed_itemsets = []
    for item_i, support_i in all_frequent.items():
        is_closed = True
        # Check against all other frequent itemsets
        for item_j, support_j in all_frequent.items():
            # If item_j is a proper superset of item_i and has the same support
            if item_i.issubset(item_j) and item_i != item_j and support_i == support_j:
                is_closed = False
                break
        if is_closed:
            closed_itemsets.append(item_i)
    return closed_itemsets


def find_maximal_frequent(all_frequent):
    """
    An itemset is maximal if none of its supersets are frequent.
    """
    maximal_itemsets = []
    all_frequent_keys = set(all_frequent.keys())
    for item_i in all_frequent_keys:
        is_maximal = True
        # Check against all other frequent itemsets
        for item_j in all_frequent_keys:
             # If item_j is a proper superset of item_i
            if item_i.issubset(item_j) and item_i != item_j:
                is_maximal = False
                break
        if is_maximal:
            maximal_itemsets.append(item_i)
    return maximal_itemsets


# ────────────────── main ──────────────────
def main():
    """Handles user input and orchestrates the analysis."""
    try:
        minsup = int(input("Min support (absolute): ").strip())
        n = int(input("Number of transactions : ").strip())
        if minsup <= 0 or n <= 0:
            sys.exit("Support and transaction count must be positive integers.")
    except (ValueError, IndexError):
        sys.exit("Need integer inputs for support and count.")

    txs = []
    print("Enter each basket (items space/comma-separated):")
    for i in range(1, n + 1):
        row = input(f"  T{i}: ").replace(",", " ").split()
        if not row:
            print("Warning: Empty basket entered.")
        txs.append(set(row))

    print("\n" + "─"*20 + " Apriori Run " + "─"*20)
    all_frequent_itemsets = get_all_frequent(txs, minsup)
    
    if not all_frequent_itemsets:
        print("\nNo frequent itemsets found with the given minimum support.")
        return

    print("\n" + "─"*20 + " Final Results " + "─"*19)

    # --- Find and Display Closed Frequent Itemsets ---
    closed_itemsets = find_closed_frequent(all_frequent_itemsets)
    print("\nAll Closed Frequent Itemsets:")
    for item in pretty(closed_itemsets):
        print(f"  {item}")
    if not closed_itemsets:
        print("  (none)")


    # --- Find and Display Maximal Frequent Itemsets ---
    maximal_itemsets = find_maximal_frequent(all_frequent_itemsets)
    print("\nAll Maximal Frequent Itemsets:")
    for item in pretty(maximal_itemsets):
        print(f"  {item}")
    if not maximal_itemsets:
        print("  (none)")


if __name__ == "__main__":
    main()