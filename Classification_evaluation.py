
#!/usr/bin/env python3
"""
class_metrics.py
----------------
Compute **per‑class precision, recall and F1** plus **micro‑ and macro‑averaged F1** and overall
**accuracy** for a multi‑class classification problem.

Usage
~~~~~
Edit the lists `y_true` and `y_pred` below *or* pass a two‑column file::

    $ python class_metrics.py -f results.csv

The CSV/TXT can be comma, semicolon, tab or space separated. First column = ground‑truth label,
second column = predicted label.
"""

import argparse
import csv
from pathlib import Path
from collections import defaultdict
from typing import List, Dict, Tuple


"""
Change the below lists to find the classification measures. 
Y_TRUE is the true labels for each object.
Y_PRED is the predicted labels for each object.
The index of the lists matches the predicted labels with the true labels.
"""
Y_TRUE = ['A','B','B','B','A','A','A','A','A','B']
Y_PRED = ['A','A','B','B','B','B','A','A','A','B']



def class_counts(y_true: List[str], y_pred: List[str]) -> Dict[str, Tuple[int, int, int]]:
    """Return per‑class (tp, fp, fn) counts in a dict."""
    labels = set(y_true) | set(y_pred)
    counts = {cls: [0, 0, 0] for cls in labels}  # tp, fp, fn
    for t, p in zip(y_true, y_pred):
        if t == p:
            counts[t][0] += 1  # TP
        else:
            counts[p][1] += 1  # FP for predicted class
            counts[t][2] += 1  # FN for true class
    return counts


def class_metrics(counts: Dict[str, Tuple[int, int, int]]) -> Dict[str, Dict[str, float]]:
    """Compute precision, recall and F1 for every class given (tp,fp,fn)."""
    metrics = {}
    for cls, (tp, fp, fn) in counts.items():
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec  = tp / (tp + fn) if (tp + fn) else 0.0
        f1   = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
        metrics[cls] = {"precision": prec, "recall": rec, "f1": f1, "tp": tp, "fp": fp, "fn": fn}
    return metrics


def micro_macro_metrics(metrics: Dict[str, Dict[str, float]]) -> Tuple[Dict[str, float], Dict[str, float]]:
    """Return micro‑ and macro‑averaged precision, recall and F1."""
    tp_total = sum(m["tp"] for m in metrics.values())
    fp_total = sum(m["fp"] for m in metrics.values())
    fn_total = sum(m["fn"] for m in metrics.values())

    micro_prec = tp_total / (tp_total + fp_total) if (tp_total + fp_total) else 0.0
    micro_rec  = tp_total / (tp_total + fn_total) if (tp_total + fn_total) else 0.0
    micro_f1   = 2 * micro_prec * micro_rec / (micro_prec + micro_rec) if (micro_prec + micro_rec) else 0.0
    micro = {"precision": micro_prec, "recall": micro_rec, "f1": micro_f1}

    prec_avg = sum(m["precision"] for m in metrics.values()) / len(metrics) if metrics else 0.0
    rec_avg  = sum(m["recall"]    for m in metrics.values()) / len(metrics) if metrics else 0.0
    macro_f1 = 2 * prec_avg * rec_avg / (prec_avg + rec_avg) if (prec_avg + rec_avg) else 0.0
    macro = {"precision": prec_avg, "recall": rec_avg, "f1": macro_f1}

    return micro, macro


def accuracy(y_true: List[str], y_pred: List[str]) -> float:
    """Overall accuracy."""
    correct = sum(t == p for t, p in zip(y_true, y_pred))
    return correct / len(y_true) if y_true else 0.0


def read_label_file(path: Path) -> Tuple[List[str], List[str]]:
    y_true, y_pred = [], []
    with path.open() as f:
        sample = f.readline()
        f.seek(0)
        dialect = csv.Sniffer().sniff(sample, delimiters=[",", ";", "\t", " "])
        reader = csv.reader(f, dialect)
        for row in reader:
            if not row:  # skip empty lines
                continue
            y_true.append(row[0].strip())
            y_pred.append(row[1].strip())
    return y_true, y_pred


def print_report(metrics: Dict[str, Dict[str, float]],
                 micro: Dict[str, float],
                 macro: Dict[str, float],
                 acc: float) -> None:
    print(f"{'Class':<10}{'Precision':>10}{'Recall':>10}{'F1':>10}")
    for cls in sorted(metrics.keys()):
        m = metrics[cls]
        print(f"{cls:<10}{m['precision']*100:10.2f}{m['recall']*100:10.2f}{m['f1']*100:10.2f}")
    print("-" * 40)
    print(f"{'Macro‑avg':<10}{macro['precision']*100:10.2f}{macro['recall']*100:10.2f}{macro['f1']*100:10.2f}")
    print(f"{'Micro‑avg':<10}{micro['precision']*100:10.2f}{micro['recall']*100:10.2f}{micro['f1']*100:10.2f}")
    print(f"{'Accuracy':<10}{acc*100:>30.2f}")


def main() -> None:
    counts = class_counts(Y_TRUE, Y_PRED)
    per_class = class_metrics(counts)
    micro, macro = micro_macro_metrics(per_class)
    acc = accuracy(Y_TRUE, Y_PRED)

    print_report(per_class, micro, macro, acc)


if __name__ == "__main__":
    main()
