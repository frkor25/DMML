import math
from collections import Counter


def euclidean_distance(p1, p2):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))


def manhattan_distance(p1, p2):
    return sum(abs(a - b) for a, b in zip(p1, p2))


def knn_classify(k, labeled_points, unknown_points, distance_metric='euclidean'):
    predictions = []

    if distance_metric == 'euclidean':
        distance_func = euclidean_distance
    elif distance_metric == 'manhattan':
        distance_func = manhattan_distance
    else:
        raise ValueError(
            "Unsupported distance metric. Choose 'euclidean' or 'manhattan'.")

    for point in unknown_points:
        # Compute distances to all labeled points
        distances = []
        for label, known_points in labeled_points.items():
            for known_point in known_points:
                dist = distance_func(point, known_point)
                distances.append((dist, label))

        # Sort by distance and pick the k nearest
        distances.sort(key=lambda x: x[0])
        k_nearest_labels = [label for _, label in distances[:k]]

        # Majority vote
        most_common_label = Counter(k_nearest_labels).most_common(1)[0][0]
        predictions.append((point, most_common_label))

    return predictions


# Example usage
if __name__ == "__main__":
    labeled = {
        'circle': [(1, 8), (2, 2), (2, 9), (4, 9), (5, 6), (6, 7), (9, 9)],
        'square': [(3, 3), (6, 1), (6, 2), (7, 3), (7, 4), (8, 3), (8, 4)]
    }
    test_points = [(4, 7)]
    k = 7

    result = knn_classify(k, labeled, test_points, distance_metric='manhattan')
    print("Predictions:", result)


