from fractions import Fraction

def solve_dice_probability():
    print("--- Discrete Random Variables Solver ---")
    
    # 1. Input the ranges for X and Y
    print("\n[Step 1: Define Random Variables]")
    x_min = int(input("Enter MIN value for X (e.g., 1): "))
    x_max = int(input("Enter MAX value for X (e.g., 6): "))
    y_min = int(input("Enter MIN value for Y (e.g., 1): "))
    y_max = int(input("Enter MAX value for Y (e.g., 8): "))
    
    # Create the sample spaces (assumes uniform/fair distribution)
    X = list(range(x_min, x_max + 1))
    Y = list(range(y_min, y_max + 1))
    
    total_outcomes = len(X) * len(Y)
    print(f"-> X can take values: {X} (Size: {len(X)})")
    print(f"-> Y can take values: {Y} (Size: {len(Y)})")
    print(f"-> Total possible grid combinations (denominator): {total_outcomes}")
    
    # 2. Compute all possible sums for Z = X + Y
    # We use a dictionary to count how many pairs result in each sum
    z_counts = {}
    for x in X:
        for y in Y:
            z_sum = x + y
            z_counts[z_sum] = z_counts.get(z_sum, 0) + 1
            
    # Print the full probability distribution table for reference
    print("\n[Step 2: Full Probability Distribution of Z = X + Y]")
    print(f"{'Sum (z)':<10}{'Count':<10}{'Probability (Fraction)':<25}{'Probability (Decimal)'}")
    print("-" * 65)
    for z in sorted(z_counts.keys()):
        count = z_counts[z]
        frac = Fraction(count, total_outcomes)
        prob_dec = count / total_outcomes
        print(f"{z:<10}{count:<10}{str(frac):<25}{prob_dec:.4f}")
        
    # 3. Interactive query loop for the exam statements
    print("\n[Step 3: Query Statements for your Exam]")
    print("Types of comparisons you can do: '>', '<', '>=', '<=', '==', '!='")
    print("Type 'exit' when you are done.")
    
    while True:
        query = input("\nEnter query (e.g., Z > 5 or Z == 4) or 'exit': ").strip()
        if query.lower() == 'exit':
            print("Exiting solver. Good luck with your exam!")
            break
            
        try:
            # Clean and parse the input string (e.g., "Z > 5" -> ">", 5)
            parts = query.replace("Z", "").strip().split()
            if len(parts) != 2:
                print("Invalid format. Please use the format: Z [operator] [number] (e.g., Z >= 7)")
                continue
                
            operator, target_val_str = parts[0], parts[1]
            target_val = int(target_val_str)
            
            # Count how many combinations satisfy the condition
            matching_combinations = 0
            matching_pairs = []
            
            for x in X:
                for y in Y:
                    z_sum = x + y
                    # Evaluate condition dynamically
                    condition = False
                    if operator == '>': condition = z_sum > target_val
                    elif operator == '<': condition = z_sum < target_val
                    elif operator == '>=': condition = z_sum >= target_val
                    elif operator == '<=': condition = z_sum <= target_val
                    elif operator == '==': condition = z_sum == target_val
                    elif operator == '!=': condition = z_sum != target_val
                    else:
                        print(f"Unknown operator '{operator}'. Use >, <, >=, <=, ==, or !=")
                        break
                        
                    if condition:
                        matching_combinations += 1
                        matching_pairs.append((x, y))
                        
            # Calculate and display results
            frac_result = Fraction(matching_combinations, total_outcomes)
            dec_result = matching_combinations / total_outcomes
            
            print(f"--- Results for {query} ---")
            print(f"Number of successful pairs: {matching_combinations} out of {total_outcomes}")
            print(f"List of pairs (X, Y) that match: {matching_pairs if len(matching_pairs) <= 10 else 'Too many to list'}")
            print(f"Exact Fraction: {frac_result}")
            print(f"Decimal Value : {dec_result:.4f}")
            
        except Exception as e:
            print(f"Error parsing query. Make sure it looks like 'Z > 5'. Details: {e}")

# Run the program
if __name__ == "__main__":
    solve_dice_probability()