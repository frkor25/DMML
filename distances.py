import numpy as np


# --- Distance Functions ---

def euclidean_distance(p, q):
    """Calculates the Euclidean distance between two points."""
    p = np.asarray(p)
    q = np.asarray(q)
    return np.sqrt(np.sum((p - q) ** 2))


def manhattan_distance(p, q):
    """Calculates the Manhattan distance between two points."""
    p = np.asarray(p)
    q = np.asarray(q)
    return np.sum(np.abs(p - q))


def chebyshev_distance(p, q):
    """Calculates the Chebyshev distance between two points."""
    p = np.asarray(p)
    q = np.asarray(q)
    return np.max(np.abs(p - q))


def weighted_euclidean_distance(p, q, w):
    """Calculates the Weighted Euclidean distance between two points."""
    p = np.asarray(p)
    q = np.asarray(q)
    w = np.asarray(w)
    return np.sqrt(np.sum(w * (p - q) ** 2))


def mahalanobis_distance(p, q, M):
    """Calculates the Mahalanobis distance between two points."""
    p = np.asarray(p)
    q = np.asarray(q)
    M = np.asarray(M)
    diff = p - q
    return np.sqrt(diff @ M @ diff.T)


# --- Helper Functions ---

def get_num_points():
    """Prompts user for the number of points and validates input."""
    while True:
        try:
            num = int(input("How many points do you want to input (at least 2)? "))
            if num >= 2:
                return num
            print("Please enter a number of points that is at least 2.")
        except ValueError:
            print("Please enter a valid integer.")


def get_point_coordinates(point_num, dim=2):
    """Prompts user for a point name and comma-separated coordinates, validates input."""
    while True:
        name = input(f"Enter a name for point {point_num} (e.g., 'A'): ").strip()
        if name:
            break
        print("Please enter a non-empty name for the point.")

    while True:
        try:
            coords = input(f"Enter {dim} coordinates for point '{name}' (e.g., '0,1' for x=0, y=1): ")
            coords = [float(x.strip()) for x in coords.split(',')]
            if len(coords) == dim:
                return name, np.array(coords)
            print(f"Please enter exactly {dim} coordinates separated by commas.")
        except ValueError:
            print("Please enter valid numbers separated by commas.")


def get_weights(dim):
    """Prompts user for comma-separated weights for weighted Euclidean distance."""
    while True:
        try:
            weights = input(f"Enter {dim} weights for weighted Euclidean distance (e.g., '0.8,0.8'): ")
            weights = [float(x.strip()) for x in weights.split(',')]
            if len(weights) == dim:
                return np.array(weights)
            print(f"Please enter exactly {dim} weights separated by commas.")
        except ValueError:
            print("Please enter valid numbers separated by commas.")


def get_mahalanobis_matrix(dim):
    """Prompts user for a dim x dim matrix for Mahalanobis distance with comma-separated input."""
    print(f"Enter a {dim}x{dim} matrix for Mahalanobis distance, row by row.")
    matrix = []
    for i in range(dim):
        while True:
            try:
                row = input(f"Enter row {i + 1} with {dim} values (e.g., '1,0' for a 2D row): ")
                row = [float(x.strip()) for x in row.split(',')]
                if len(row) == dim:
                    matrix.append(row)
                    break
                print(f"Please enter exactly {dim} values for row {i + 1} separated by commas.")
            except ValueError:
                print("Please enter valid numbers separated by commas.")
    return np.array(matrix)


def choose_distance_metric():
    """Prompts user to choose a distance metric and returns the choice and symbol."""
    print("\nAvailable distance metrics:")
    print("1. Euclidean Distance (d_2)")
    print("2. Manhattan Distance (d_1)")
    print("3. Chebyshev Distance (d_∞)")
    print("4. Weighted Euclidean Distance (d_w)")
    print("5. Mahalanobis Distance (d_M)")
    while True:
        choice = input("Enter the number of the distance metric you want to calculate (1-5): ")
        if choice in ['1', '2', '3', '4', '5']:
            choice = int(choice)
            symbols = {
                1: "d_2",
                2: "d_1",
                3: "d_∞",
                4: "d_w",
                5: "d_M"
            }
            return choice, symbols[choice]
        print("Please enter a number between 1 and 5.")


def want_another_metric():
    """Prompts user to calculate another distance metric."""
    while True:
        response = input("\nWould you like to calculate another distance metric? (yes/no): ").strip().lower()
        if response in ['yes', 'y']:
            return True
        elif response in ['no', 'n']:
            return False
        print("Please enter 'yes' or 'no'.")


# --- Main Program ---

if __name__ == "__main__":
    print("Welcome to the Distance Calculator!")

    # Get number of points
    num_points = get_num_points()

    # Get dimension (assuming all points have the same dimension, default 2D)
    dim = 2  # You can modify this or prompt for dimension if needed

    # Input points with names
    points = []
    print(f"\nEnter names and coordinates for {num_points} points in {dim}D space.")
    point_names = set()  # To check for duplicate names
    for i in range(num_points):
        name, coords = get_point_coordinates(i + 1, dim)
        if name in point_names:
            print(f"Warning: Name '{name}' is already used. Using it again may cause confusion.")
        point_names.add(name)
        points.append((name, coords))

    # Display entered points
    print("\nYou entered the following points:")
    for name, coords in points:
        print(f"Point '{name}': {coords}")

    # Loop to allow multiple distance metric calculations
    while True:
        # Choose distance metric
        metric, symbol = choose_distance_metric()

        # Get additional inputs if needed
        weights = None
        M = None
        if metric == 4:  # Weighted Euclidean
            weights = get_weights(dim)
        elif metric == 5:  # Mahalanobis
            M = get_mahalanobis_matrix(dim)

        # Calculate distances between all pairs of points
        print("\nCalculating distances between all pairs of points:")
        for i in range(num_points):
            for j in range(i + 1, num_points):
                name_i, p = points[i]
                name_j, q = points[j]
                if metric == 1:
                    dist = euclidean_distance(p, q)
                    metric_name = "Euclidean"
                elif metric == 2:
                    dist = manhattan_distance(p, q)
                    metric_name = "Manhattan"
                elif metric == 3:
                    dist = chebyshev_distance(p, q)
                    metric_name = "Chebyshev"
                elif metric == 4:
                    dist = weighted_euclidean_distance(p, q, weights)
                    metric_name = "Weighted Euclidean"
                elif metric == 5:
                    dist = mahalanobis_distance(p, q, M)
                    metric_name = "Mahalanobis"

                print(f"{metric_name} distance (\\({symbol}\\)) between '{name_i}' and '{name_j}': {dist:.4f}")

        # Ask if user wants to calculate another metric
        if not want_another_metric():
            break

    print("\nThank you for using the Distance Calculator!")