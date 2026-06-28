#!/usr/bin/env python3
"""
dbscan_reachability.py
----------------------

Prints:
  • Core / Border / Noise
  • Directly density-reachable pairs
  • Density-reachable pairs
  • Density-connected pairs

Uses Manhattan distance, counts the query object in its own ε-neighbourhood.
"""

# === 1. EDIT THESE AS NEEDED ===
POINTS = [
    ("A", 2, 1),
    ("B", 1, 2),
    ("C", 3, 2),
    ("D", 6, 2),
    ("E", 1, 3),
    ("F", 4, 5),
    ("G", 2, 4),
    ("H", 3, 4),
    ("I", 6, 4),
    ("J", 3, 5),
    ("K", 5, 5),
    ("L", 8, 5),
    ("M", 3, 6),
    ("N", 6, 6),
    ("O", 7, 6),
    ("P", 2, 7),
    ("Q", 4, 7),
    ("R", 7, 7),
    ("S", 5, 8),
]
EPS    = 1
MINPTS = 3
# ===============================

from typing import Dict, List, Set, Tuple
from collections import defaultdict, deque

Point = Tuple[float, float]
PointDict = Dict[str, Point]


def manhattan(p: Point, q: Point) -> float:
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def ε_neighbours(coords: List[Point], i: int, ε: float) -> List[int]:
    return [j for j, q in enumerate(coords) if manhattan(coords[i], q) <= ε]


def classify(points: PointDict, ε: float, min_pts: int):
    labels = list(points.keys())
    coords = [points[l] for l in labels]
    nbhds = [ε_neighbours(coords, i, ε) for i in range(len(coords))]
    is_core = [len(n) >= min_pts for n in nbhds]
    return labels, nbhds, is_core


def directly_density_reachable(labels, nbhds, is_core) -> Set[Tuple[str, str]]:
    return {
        (labels[p], labels[q])
        for p, nb in enumerate(nbhds) if is_core[p]
        for q in nb
    }


def density_reachable(labels, direct: Set[Tuple[str, str]]) -> Set[Tuple[str, str]]:
    graph: Dict[str, List[str]] = defaultdict(list)
    for a, b in direct:
        graph[a].append(b)

    reachable = set(direct)
    for start in labels:
        seen = set()
        queue = deque(graph[start])
        while queue:
            curr = queue.popleft()
            if curr in seen:
                continue
            seen.add(curr)
            reachable.add((start, curr))
            for nbr in graph[curr]:
                if nbr not in seen:
                    queue.append(nbr)
    return reachable


def density_connected(labels, reach: Set[Tuple[str, str]]) -> Set[Tuple[str, str]]:
    by_origin: Dict[str, Set[str]] = defaultdict(set)
    for o, q in reach:
        by_origin[o].add(q)
    for lbl in labels:
        by_origin[lbl].add(lbl)

    connected = set()
    for origin, pts in by_origin.items():
        for p in pts:
            for q in pts:
                if p < q:
                    connected.add((p, q))
    return connected


def main():
    # Build dict and classify
    points = {lbl: (x, y) for lbl, x, y in POINTS}
    labels, nbhds, is_core = classify(points, EPS, MINPTS)

    # Core / border / noise
    status: Dict[str, str] = {}
    for i, lbl in enumerate(labels):
        if is_core[i]:
            status[lbl] = "core"
        elif any(is_core[j] for j in nbhds[i]):
            status[lbl] = "border"
        else:
            status[lbl] = "noise"

    width = max(len(lbl) for lbl in labels) + 2
    print(f"\n=== ε = {EPS}, MinPts = {MINPTS} ===\n")
    print("Point".ljust(width) + "Type")
    print("-" * (width + 6))
    for lbl in sorted(labels):
        print(f"{lbl:<{width}}{status[lbl]}")
    print()

    # Reachability
    direct = directly_density_reachable(labels, nbhds, is_core)
    reach  = density_reachable(labels, direct)
    conn   = density_connected(labels, reach)

    print("Directly density-reachable pairs:")
    if direct:
        for a, b in sorted(direct):
            print(f"  {a} ➜ {b}  ({b} is directly density-reachable from {a})")
    else:
        print("  (none)")
    print()

    print("Density-reachable pairs:")
    if reach:
        for a, b in sorted(reach):
            print(f"  {a} ⇝ {b}  ({b} is density-reachable from {a})")
    else:
        print("  (none)")
    print()

    print("Density-connected pairs:")
    if conn:
        for p, q in sorted(conn):
            print(f"  {{{p}, {q}}}  ({p} and {q} are density-connected)")
    else:
        print("  (none)")
    print()


if __name__ == "__main__":
    main()
