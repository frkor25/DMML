# TD^2
import numpy as np
# lower TD^2 indicates a better clustering solution

# Input values for A, B, C, D, E, F, G
A = 1
B = 3
C = 5
D = 7
E = 10
F = 11
G = 12

# A = 1
# B = 3
# C = 4
# D = 6
# E = 8
# F = 10
# G = 12

# Define all data points
data = [A, B, C, D, E, F, G]

# Define the three clustering solutions
S1 = [[A, B, C], [D, E, F, G]]  # {A, B, C}, {D, E, F, G}
S2 = [[A, B], [C, D], [E, F, G]]  # {A, B}, {C, D}, {E, F, G}
S3 = [[A, B, C, D], [E, F, G]]  # {A, B, C, D}, {E, F, G}


# Function to calculate total TD^2 for a clustering solution
def total_td2(clusters):
    td2_total = 0
    for cluster in clusters:
        mean = np.mean(cluster)
        td2_total += np.sum((np.array(cluster) - mean) ** 2)
    return td2_total


# Calculate TD^2 for each solution
td2_S1 = total_td2(S1)
td2_S2 = total_td2(S2)
td2_S3 = total_td2(S3)

# Print results
print(f"TD^2 for S1: {td2_S1}")
print(f"TD^2 for S2: {td2_S2}")
print(f"TD^2 for S3: {td2_S3}")

# Note: Lower TD^2 indicates a better clustering solution

# For a TD^2 score, a lower score is generally considered better
