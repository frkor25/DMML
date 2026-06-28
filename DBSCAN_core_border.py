#!/usr/bin/env python3
"""
dbscan_list.py
--------------

• Put your data in POINTS.
• Put one or more (ε, MinPts) pairs in PARAMS.
• Run the file — it prints whether every point is
  "core", "border", or "noise" for each parameter set.

Manhattan (ℓ1) distance is used, matching the exercise.
Python ≥3.8, no external libraries required.
"""

# --------------------------------------------------------------------------- #
# 1. EDIT THESE LISTS                                                         #
# --------------------------------------------------------------------------- #

POINTS = [
    # ("label", x, y)
    ("A", 4, 1),
    ("B", 1, 2),
    ("C", 5, 2),
    ("D", 7, 2),
    ("E", 1, 3),
    ("F", 6, 3),
    ("G", 2, 4),
    ("H", 5, 4),
    ("I", 7, 4),
    ("J", 4, 5),
    ("K", 6, 5),
    ("L", 8, 5),
    ("M", 2, 6),
    ("N", 3, 6),
    ("O", 7, 6),
    ("P", 2, 7),
    ("Q", 4, 7),
    ("R", 8, 7),
    ("S", 3, 8),

    # add / remove as needed …
]

PARAMS = [
    # (epsilon, MinPts)
    (2, 4),
    (1,2)
    # add more tuples to test other settings …
]

# --------------------------------------------------------------------------- #
# 2. NOTHING BELOW HERE NEEDS TO CHANGE                                       #
# --------------------------------------------------------------------------- #

from typing import Dict, List, Tuple

Point = Tuple[float, float]
PointDict = Dict[str, Point]


def manhattan(p: Point, q: Point) -> float:
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def region_query(points: List[Point], i: int, eps: float) -> List[int]:
    return [j for j, q in enumerate(points) if manhattan(points[i], q) <= eps]


def classify(points_dict: PointDict, eps: float, min_pts: int) -> Dict[str, str]:
    labels = list(points_dict.keys())
    coords = [points_dict[l] for l in labels]

    neigh = [region_query(coords, i, eps) for i in range(len(coords))]
    is_core = [len(n) >= min_pts for n in neigh]

    categories: Dict[str, str] = {}
    for i, lbl in enumerate(labels):
        if is_core[i]:
            categories[lbl] = "core"
        elif any(is_core[j] for j in neigh[i]):
            categories[lbl] = "border"
        else:
            categories[lbl] = "noise"
    return categories


def main() -> None:
    # Turn the editable list into an internal dict
    points_dict: PointDict = {lbl: (x, y) for lbl, x, y in POINTS}

    # Width for pretty printing
    label_width = max(len(lbl) for lbl, *_ in POINTS) + 2

    for idx, (eps, min_pts) in enumerate(PARAMS, 1):
        print(f"\n=== Result set {idx}: ε = {eps}, MinPts = {min_pts} ===")
        result = classify(points_dict, eps, min_pts)
        for lbl in sorted(result):
            print(f"{lbl:<{label_width}} {result[lbl]}")
    print()


if __name__ == "__main__":
    main()
