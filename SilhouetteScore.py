# Silhouette
# A higher Silhouette score indicates a better clustering solution
#>= 0.25 little or no meaningful structure
#>= 0.25 to 0.50 weak structure
#>= 0.50 to 0.70 reasonable structure
#>= 0.70 to 1.00 strong structure
import numpy as np
from sklearn.metrics import silhouette_score

# Input values for A, B, C, D, E, F, G
# A = 2
# B = 4
# C = 6
# D = 10
# E = 14
# F = 16
# G = 18

A = 2
B = 4
C = 6
D = 10
E = 14
F = 16
G = 18


# Define all data points as a 2D array
data = np.array([[A], [B], [C], [D], [E], [F], [G]])
# data = np.array([[1,5], [2,3], [3,4], [10,1], [7,7], [7,8], [7,9],[6,8]])

# Define the three clustering solutions
# S1 = [0, 0, 1, 1, 1, 2, 2]  # {A, B, C} -> 0, {D, E, F, G} -> 1
# S2 = [0, 0, 1, 1, 2, 2, 2]  # {A, B} -> 0, {C, D} -> 1, {E, F, G} -> 2
# S3 = [0, 0, 0, 0, 1, 1, 1]  # {A, B, C, D} -> 0, {E, F, G} -> 1

S1 = [0, 0, 0, 1, 1, 1, 1]  # {A, B, C} -> 0, {D, E, F, G} -> 1
S2 = [0, 0, 1, 1, 2, 2, 2]  # A,B  C,D  E,F
S3 = [0, 0, 0, 0, 1, 1, 1]  # {A, B, C, D} -> EFG


# Calculate Silhouette score for each solution
sil_score_S1 = silhouette_score(data, S1)
sil_score_S2 = silhouette_score(data, S2)
sil_score_S3 = silhouette_score(data, S3)

# Print results
print(f"Silhouette score for S1: {sil_score_S1}")
print(f"Silhouette score for S2: {sil_score_S2}")
print(f"Silhouette score for S3: {sil_score_S3}")

# Note: Higher Silhouette score indicates a better clustering solution
# A high Silhouette score is good. The score ranges from -1 to 1
