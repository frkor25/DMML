import numpy as np
# higher silhouette score indicates a better clustering solution
# =< 0.25 no good cluster
# 0.25 - 0.5 weak cluster
# 0.5 - 0.75 reasonable cluster
# 0.75 - 1.0 strong cluster
# Input data points
data = np.array([[1], [3], [5], [7], [10], [11], [12]])
# data = np.array([[1], [3], [4], [6], [8], [10], [12]])
# data = np.array([[2], [4], [6], [10], [14], [16], [18]])

# the values in the clustering solutions correspond to the indices of the data points
# so: S1 = [0, 0, 0, 1, 1, 1, 1] means data points at indices 0, 1, 2 belong to cluster 0, 
# and data points at indices 3, 4, 5, 6 belong to cluster 1

# Clustering solutions
S1 = [0, 0, 0, 1, 1, 1, 1]  # {1,3,5}, {7,10,11,12}
S2 = [0, 0, 1, 1, 2, 2, 2]  # {1,3}, {5,7}, {10,11,12}
S3 = [0, 0, 0, 0, 1, 1, 1]  # {1,3,5,7}, {10,11,12}

# S1 = [0, 0, 0, 1, 1, 1, 1]  # {A,B,C}, {D,E,F,G}
# S2 = [0, 0, 1, 1, 2, 2, 2]  # {A,B}, {C,D}, {E,F,G}
# S3 = [0, 0, 0, 0, 1, 1, 1]  # {A,B,C,D}, {E,F,G}

# S1 = [0, 0, 0, 1, 1, 1, 1]  # {A,B,C}, {D,E,F,G}
# S2 = [0, 0, 1, 1, 2, 2, 2]  # {A,B}, {C,D}, {E,F,G}
# S3 = [0, 0, 0, 0, 1, 1, 1]  # {A,B,C,D}, {E,F,G}


# Simplified silhouette coefficient
def simplified_silhouette(data, labels):
    clusters = np.unique(labels)
    centroids = {c: np.mean(data[labels == c], axis=0)[0] for c in clusters}
    scores = []

    for i, point in enumerate(data):
        own_cluster = labels[i]
        a = abs(point[0] - centroids[own_cluster])
        b = min(abs(point[0] - centroids[c]) for c in clusters if c != own_cluster)
        score = (b - a) / max(a, b) if max(a, b) != 0 else 0
        scores.append(score)

    return round(np.mean(scores), 5)


# Print results
print(f"Simplified silhouette score for S1: {simplified_silhouette(data, S1)}")
print(f"Simplified silhouette score for S2: {simplified_silhouette(data, S2)}")
print(f"Simplified silhouette score for S3: {simplified_silhouette(data, S3)}")
