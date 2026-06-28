#ROC AUC
# higher score are better, 1.0 is perfect, 0.5 is random guessing, and below 0.5 is worse than random guessing.
import numpy as np
from sklearn.metrics import roc_auc_score, roc_curve
import matplotlib.pyplot as plt

def calculate_and_plot_roc_auc():
    """
    This script evaluates five outlier detection methods based on their rankings
    of a dataset of ten points. It calculates and prints the ROC AUC for each
    method and plots their ROC curves for visual comparison.
    """
    
    # --- 1. Define the Dataset and Ground Truth ---
    
    # All points in the dataset
    all_points = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'] #<---------------------------------------------------
    all_points.sort() # Ensure a consistent canonical order

    # The points that are known to be outliers
    true_outliers = {'A', 'B'} #<---------------------------------------------------

    # Create the 'y_true' array for scikit-learn.
    # It's a binary list where 1 means it's a true outlier and 0 means it's not.
    y_true = np.array([1 if point in true_outliers else 0 for point in all_points])

    # --- 2. Define the Rankings from Each Method ---
    
    # These are the rankings delivered by each outlier detection method (m1 to m5).
    # The order is from the most likely outlier (top-rank) to the least likely.
    method_rankings = {
        'm1': ['C', 'D', 'A', 'E', 'F', 'B', 'G', 'H', 'I', 'J'],#<---------------------------------------------------
        'm2': ['A', 'C', 'D', 'E', 'J', 'G', 'H', 'B', 'I', 'F'],#<---------------------------------------------------
        'm3': ['D', 'I', 'A', 'E', 'F', 'G', 'B', 'H', 'C', 'J'],#<---------------------------------------------------
        'm4': ['E', 'J', 'I', 'A', 'B', 'F', 'G', 'H', 'C', 'D'],#<---------------------------------------------------
        'm5': ['F', 'A', 'E', 'J', 'H', 'D', 'C', 'B', 'I', 'G']#<----------------------------------------------------
    }

    # --- 3. Calculate ROC AUC and Prepare for Plotting ---
    
    print("--- ROC AUC Scores for Outlier Detection Methods ---")
    
    plt.figure(figsize=(10, 8))
    
    results = {}

    for method_name, ranking in method_rankings.items():
        # Scikit-learn's roc_auc_score function needs scores, not just ranks.
        # We can convert the ranking into a score. A higher rank (earlier in the list)
        # should get a higher score. We'll assign scores from 10 down to 1.
        
        # Create a mapping from point -> score
        score_map = {point: len(all_points) - i for i, point in enumerate(ranking)}
        
        # Create the 'y_score' array in the canonical order of all_points.
        y_score = np.array([score_map[point] for point in all_points])
        
        # Calculate the ROC AUC score
        auc_score = roc_auc_score(y_true, y_score)
        results[method_name] = auc_score
        
        print(f"Method '{method_name}': ROC AUC = {auc_score:.4f}")
        
        # Calculate the False Positive Rate (FPR) and True Positive Rate (TPR) for plotting
        fpr, tpr, _ = roc_curve(y_true, y_score)
        
        # Plot the ROC curve for this method
        plt.plot(fpr, tpr, label=f'{method_name} (AUC = {auc_score:.2f})')

    # --- 4. Finalize and Show the Plot ---
    
    # Plot the line for a random classifier (AUC = 0.5)
    plt.plot([0, 1], [0, 1], 'k--', label='Random Classifier (AUC = 0.5)')
    
    # Add titles and labels for clarity
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curves for Outlier Detection Methods')
    plt.legend(loc='lower right')
    plt.grid(True)
    
    # Display the plot
    #
    plt.show()

    return results

if __name__ == '__main__':
    # Run the main function
    calculated_results = calculate_and_plot_roc_auc()

#In short, a higher ROC AUC is better.