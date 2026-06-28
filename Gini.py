#!/usr/bin/env python3
# gini_utils.py  –  MODE="tables" for Gini score tables,
#                   MODE="tree"   for the full Gini decision tree
# ------------------------------------------------------------------
# LOW!!!! low Gini score indicates a better attribute split
import pandas as pd
from collections import Counter
"""
HEADERS = ["student", "little finger", "head line", "fate line", "passed exam"]
ROWS = [
    [1, "straight", "long", "invisible", "yes"],
    [2, "bent", "long", "invisible", "yes"],
    [3, "straight", "long", "deep", "no"],
    [4, "straight", "long", "invisible", "no"],
    [5, "straight", "long", "invisible", "yes"],
    [6, "bent", "long", "invisible", "yes"],
    [7, "bent", "short", "deep", "no"],
    [8, "straight", "short", "deep", "no"],
    [9, "bent", "short", "invisible", "no"],
    [10, "straight", "short", "deep", "yes"],
]
TARGET_COL = "passed exam"  # class label column
ROOT_ATTR = "head line"  # None ⇒ let program pick best root
MODE = "tables"  # "tables"  or  "tree"

HEADERS = ["id", "x1", "x2", "x3", "y"]
ROWS = [
    [1, "A", "C", "E", "-1"],
    [2, "A", "C", "F", "+1"],
    [3, "A", "D", "E", "-1"],
    [4, "A", "D", "F", "+1"],
    [5, "A", "C", "F", "-1"],
    [6, "B", "C", "E", "-1"],
    [7, "B", "D", "E", "+1"],
    [8, "B", "C", "E", "+1"],
    [9, "B", "D", "F", "+1"],
    [10, "B", "C", "F", "-1"],
]
TARGET_COL = "y"  # class label column
ROOT_ATTR = "x1"  # None ⇒ let program pick best root
MODE = "tables"  # "tables"  or  "tree"
"""
# ──────────── USER  INPUT ──────────────────────────────────────────
HEADERS = ["id", "forecast", "humidity", "wind", "play tennis"]
ROWS = [
    [1, "sunny", "high", "weak", "no"],
    [2, "sunny", "high", "strong", "no"],
    [3, "rainy", "high", "weak", "yes"],
    [4, "rainy", "normal", "weak", "yes"],
    [5, "rainy", "normal", "strong", "no"],
    [6, "sunny", "high", "weak", "no"],
    [7, "sunny", "normal", "weak", "yes"],
    [8, "rainy", "normal", "weak", "no"],
    [9, "sunny", "normal", "strong", "yes"],
    [10, "rainy", "high", "strong", "no"],
]
TARGET_COL = "play tennis"  # class label column
ROOT_ATTR = "humidity"  # None ⇒ let program pick best root
MODE = "tables"  # "tables"  or  "tree"

# LOW!!!! low Gini score indicates a better attribute split

# ------------------------------------------------------------------


# ──────────── Gini helpers ─────────────────────────────────────────
def gini_impurity(labels):
    n = len(labels)
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())


def weighted_child_gini(df, attr, target):
    n = len(df)
    return sum(
        (len(child) / n) * gini_impurity(child[target]) for _, child in df.groupby(attr)
    )


def best_attribute(df, attrs, target):
    return min(attrs, key=lambda a: weighted_child_gini(df, a, target))


# ──────────── A.  TABLE REPORTER  (MODE="tables") ──────────────────
def report_gini_tables(df, target, root_attr=None, indent=""):
    id_cols = [c for c in df.columns if df[c].nunique() == len(df)]
    predictors = [c for c in df.columns if c not in id_cols + [target]]

    print(f"{indent}Weighted Gini per attribute:")
    for a in predictors:
        if a not in df.columns or a == root_attr:
            continue
        g = weighted_child_gini(df, a, target)
        print(f"{indent}  {a:<15} {g:.4f}")
    best = best_attribute(
        df,
        [a for a in predictors if a in df.columns and a != root_attr],
        target,
    )
    print(f"{indent}→ Best attribute: {best}\n")

    # branch tables if a root was fixed
    if root_attr:
        for v, branch in df.groupby(root_attr):
            print(f"{indent}=== Branch {root_attr} = {v} ===")
            report_gini_tables(branch, target, root_attr=None, indent=indent + "  ")


# ──────────── B.  DECISION-TREE (MODE="tree") ──────────────────────
class Node:
    def __init__(self, attribute=None, label=None):
        self.attribute = attribute
        self.label = label
        self.children = {}


def build_tree(df, attrs, target):
    labels = df[target].tolist()
    if len(set(labels)) == 1:  # pure leaf
        return Node(label=labels[0])
    if not attrs:  # no attrs left
        majority = Counter(labels).most_common(1)[0][0]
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

    if MODE == "tables":
        print("\n=== Overall dataset ===")
        report_gini_tables(df, TARGET_COL, root_attr=ROOT_ATTR)

    elif MODE == "tree":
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
