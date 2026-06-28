#!/usr/bin/env python3
"""
friendly_cluster_metrics.py

Compute a simplified silhouette score and TD² for your labeled data,
with interactive prompts and explanations.
"""

import math
from typing import Dict, List, Tuple


def euclidean_distance(p1: Tuple[float, ...], p2: Tuple[float, ...]) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


def manhattan_distance(p1: Tuple[float, ...], p2: Tuple[float, ...]) -> float:
    return sum(abs(a - b) for a, b in zip(p1, p2))


def get_distance_function() -> Tuple[str, callable]:
    """Ask the user which metric to use, and return its name+function."""
    while True:
        choice = input("Choose distance metric: [1] Euclidean  [2] Manhattan  → ").strip()
        if choice == '1':
            return 'euclidean', euclidean_distance
        if choice == '2':
            return 'manhattan', manhattan_distance
        print("  ❗ Invalid choice. Please type 1 or 2.")


def read_labeled_points() -> Dict[str, List[Tuple[float, ...]]]:
    """
    Prompt the user to enter classes and their points.
    Returns a dict: { label: [ (x1, y1), (x2, y2), … ] }
    """
    data: Dict[str, List[Tuple[float, ...]]] = {}
    print("\nEnter your classes and points.")
    print("Type an empty class name when you’re done.\n")
    while True:
        label = input("Class label (e.g. A, T, C), or ENTER to finish: ").strip()
        if not label:
            break
        pts: List[Tuple[float, ...]] = []
        print(f"  Now enter points for class '{label}'.")
        print("  Format: x,y  (e.g. 1.0,5.5).  ENTER empty line to finish this class.")
        while True:
            raw = input("   Point → ").strip()
            if not raw:
                break
            try:
                x_str, y_str = raw.split(',')
                pts.append((float(x_str), float(y_str)))
            except Exception:
                print("    ❗ Invalid format. Use x,y (two numbers).")
        data[label] = pts
        print(f"  → Recorded {len(pts)} points for class '{label}'.\n")
    return data


def simplified_silhouette(
    class_points: Dict[str, List[Tuple[float, ...]]],
    dist_func: callable
) -> float:
    """
    Compute the mean silhouette over all points,
    where s(i) = (b(i) - a(i)) / max(a(i), b(i)).
    a(i) is avg distance to own class; b(i) is min avg distance to any other class.
    """
    all_pts = [(lbl, pt) for lbl, pts in class_points.items() for pt in pts]
    silhouettes: List[float] = []

    for lbl_i, pt_i in all_pts:
        own = class_points[lbl_i]
        # a(i): average distance to other points in same class
        if len(own) > 1:
            a = sum(dist_func(pt_i, q) for q in own if q != pt_i) / (len(own) - 1)
        else:
            a = 0.0

        # b(i): smallest average distance to any other class
        b = float('inf')
        for lbl_j, pts_j in class_points.items():
            if lbl_j == lbl_i:
                continue
            avg = sum(dist_func(pt_i, q) for q in pts_j) / len(pts_j)
            b = min(b, avg)

        # silhouette for this point
        s = (b - a) / max(a, b) if max(a, b) != 0 else 0.0
        silhouettes.append(s)

    return sum(silhouettes) / len(silhouettes) if silhouettes else 0.0


def td_squared(class_points: Dict[str, List[Tuple[float, ...]]]) -> float:
    """
    Compute TD² = sum_c |C_c| * ||μ_c - μ_global||²
    where μ_c is mean of class c, μ_global is overall mean.
    """
    # flatten and compute global mean
    all_pts = [pt for pts in class_points.values() for pt in pts]
    dim = len(all_pts[0])
    μ_global = tuple(sum(coords[i] for coords in all_pts) / len(all_pts) for i in range(dim))

    td2 = 0.0
    for lbl, pts in class_points.items():
        μ_c = tuple(sum(coords[i] for coords in pts) / len(pts) for i in range(dim))
        # squared distance between means
        dist2 = sum((μ_c[i] - μ_global[i])**2 for i in range(dim))
        td2 += len(pts) * dist2

    return td2


def main():
    print("\n✨  Welcome to the clustering‐metrics calculator!")
    # 1. Read data
    data = read_labeled_points()
    if not data:
        print("No data entered. Exiting.")
        return

    # 2. Choose metric
    metric_name, dist_func = get_distance_function()
    print(f"\nUsing **{metric_name}** distance.\n")

    # 3. Compute scores
    silhouette = simplified_silhouette(data, dist_func)
    td2_value = td_squared(data)

    # 4. Display with explanations
    print("Results:")
    print("--------")
    print(f"• Simplified Silhouette score: {silhouette:.4f}")
    if silhouette < 0:
        print("  🔻 Negative silhouette → clusters overlap poorly.")
    elif silhouette < 0.5:
        print("  ⚖️ Moderate silhouette → some overlap between clusters.")
    else:
        print("  👍 Good silhouette → well‐separated clusters.")

    print(f"\n• TD² (total dispersion squared): {td2_value:.4f}")
    print("  Lower TD² means your class‐means are closer to the global mean → tighter clustering overall.\n")

    print("Thank you for using the calculator! 🎉\n")


if __name__ == "__main__":
    main()
