#!/usr/bin/env python3
# entropy_utils.py  –  put MODE="tables" for gain tables,
#                      MODE="tree" for the full decision tree
# --------------------------------------------------------------------
import pandas as pd
from collections import Counter
from math import log2

# ──────────── USER  INPUT ──────────────────────────────────────────
HEADERS = ['student', 'little finger', 'head line',
           'fate line', 'passed exam']
ROWS = [
    [1,  'straight', 'long',  'invisible', 'yes'],
    [2,  'bent',     'long',  'invisible', 'yes'],
    [3,  'straight', 'long',  'deep',      'no'],
    [4,  'straight', 'long',  'invisible', 'no'],
    [5,  'straight', 'long',  'invisible', 'yes'],
    [6,  'bent',     'long',  'invisible', 'yes'],
    [7,  'bent',     'short', 'deep',      'no'],
    [8,  'straight', 'short', 'deep',      'no'],
    [9,  'bent',     'short', 'invisible', 'no'],
    [10, 'straight', 'short', 'deep',      'yes'],
]
TARGET_COL = 'passed exam'   # class label column
ROOT_ATTR  = 'head line'     # put None if NO pre-chosen root
MODE       = 'tables'        # "tables"  or  "tree"
# -------------------------------------------------------------------

# ──────────── entropy / information-gain helpers ───────────────────
def entropy(labels):
    n = len(labels)
    counts = Counter(labels)
    return -sum((c / n) * log2(c / n) for c in counts.values())

def weighted_child_entropy(df, attr, target):
    n = len(df)
    return sum(
        (len(child) / n) * entropy(child[target])
        for _, child in df.groupby(attr)
    )

def best_attribute(df, attrs, target):
    return min(attrs, key=lambda a: weighted_child_entropy(df, a, target))

# ──────────── A.  TABLE REPORTER  (MODE="tables") ──────────────────
def report_gain_tables(df, target, root_attr=None, indent=''):
    id_cols = [c for c in df.columns if df[c].nunique() == len(df)]
    predictors = [c for c in df.columns if c not in id_cols + [target]]

    parent_ent = entropy(df[target])
    print(f"{indent}Weighted child entropy  /  information gain:")
    for a in predictors:
        if a not in df.columns or a == root_attr:
            continue
        child_ent = weighted_child_entropy(df, a, target)
        gain = parent_ent - child_ent
        print(f"{indent}  {a:<15} {child_ent:>7.4f}   (gain {gain:.4f})")
    best = best_attribute(
        df,
        [a for a in predictors if a in df.columns and a != root_attr],
        target,
    )
    print(f"{indent}→ Best attribute: {best}\n")

    # per-branch tables if a root was fixed
    if root_attr:
        for v, branch in df.groupby(root_attr):
            print(f"{indent}=== Branch {root_attr} = {v} ===")
            report_gain_tables(branch, target, root_attr=None, indent=indent+'  ')

# ──────────── B.  DECISION-TREE BUILDER  (MODE="tree") ─────────────
class Node:
    def __init__(self, attribute=None, label=None):
        self.attribute = attribute
        self.label = label
        self.children = {}

def build_tree(df, attrs, target):
    labels = df[target].tolist()
    if len(set(labels)) == 1:
        return Node(label=labels[0])                       # pure leaf
    if not attrs:
        majority = Counter(labels).most_common(1)[0][0]    # no attrs left
        return Node(label=majority)

    best = best_attribute(df, attrs, target)
    node = Node(attribute=best)
    remaining = [a for a in attrs if a != best]
    for v, subset in df.groupby(best):
        node.children[v] = build_tree(subset, remaining, target)
    return node

def print_tree(node, depth=0):
    ind = "  " * depth
    if node.label is not None:
        print(f"{ind}-> {node.label}")
        return
    print(f"{ind}[{node.attribute}]")
    for v, child in node.children.items():
        print(f"{ind}  {v}:")
        print_tree(child, depth + 1)

# ──────────── main orchestration ───────────────────────────────────
def main():
    df = pd.DataFrame(ROWS, columns=HEADERS)
    id_cols = [c for c in df.columns if df[c].nunique() == len(df)]
    predictors = [c for c in df.columns if c not in id_cols + [TARGET_COL]]

    if MODE == 'tables':
        print("\n=== Overall dataset ===")
        report_gain_tables(df, TARGET_COL, root_attr=ROOT_ATTR)

    elif MODE == 'tree':
        if ROOT_ATTR:
            root = Node(attribute=ROOT_ATTR)
            for v, subset in df.groupby(ROOT_ATTR):
                remain = [a for a in predictors if a != ROOT_ATTR]
                root.children[v] = build_tree(subset, remain, TARGET_COL)
        else:
            root = build_tree(df, predictors, TARGET_COL)

        print("\n===== Decision tree =====")
        print_tree(root)

    else:
        raise ValueError("MODE must be 'tables' or 'tree'.")

if __name__ == "__main__":
    main()
