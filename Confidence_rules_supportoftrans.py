def calculate_support(transactions, itemset):
    count = sum(1 for transaction in transactions if all(item in transaction for item in itemset))
    return count / len(transactions) if len(transactions) > 0 else 0


def calculate_confidence(transactions, antecedent, consequent):
    union = antecedent + consequent
    support_union = calculate_support(transactions, union)
    support_antecedent = calculate_support(transactions, antecedent)
    return support_union / support_antecedent if support_antecedent > 0 else 0


def main():
    # Input transactions
    print("Enter transactions (one per line, items separated by space, empty line to finish):")
    transactions = []
    while True:
        line = input().strip()
        if not line:
            break
        transactions.append(line.split())

    # Input rules
    print("Enter rules (one per line, format: 'A B C => D E F', empty line to finish):")
    rules = []
    while True:
        line = input().strip()
        if not line:
            break
        antecedent, consequent = line.split("=>")
        rules.append((antecedent.strip().split(), consequent.strip().split()))

    # Calculate and display results
    print("\nResults:")
    for ante, cons in rules:
        support_ante = calculate_support(transactions, ante)
        support_union = calculate_support(transactions, ante + cons)
        confidence = calculate_confidence(transactions, ante, cons)
        print(f"Rule: {ante} => {cons}")
        print(f"  Support({ante}): {support_ante:.3f}")
        print(f"  Support({ante + cons}): {support_union:.3f}")
        print(f"  Confidence: {confidence:.3f}\n")

    # Example of calculating support for individual itemsets
    print("Enter itemsets to calculate support (one per line, items separated by space, empty line to finish):")
    while True:
        line = input().strip()
        if not line:
            break
        itemset = line.split()
        support = calculate_support(transactions, itemset)
        print(f"Support({itemset}): {support:.3f}")


if __name__ == "__main__":
    main()