# Base rule details
base_antecedent = {'A', 'B', 'C'}
base_consequent = {'D'}
minconf = 0.55  # Minimum confidence threshold
minsup = 0.05  # Minimum support threshold
total_transactions = 100  # Total number of transactions (for normalization)


# Generate hypothetical support count scenarios
def generate_support_scenarios(ant_set, con_set):
    """
    Generate multiple support count scenarios for itemsets involved in the rule and base rule.
    Returns a list of dictionaries, each containing support counts for relevant itemsets.
    """
    rule_itemsets = [
        frozenset(ant_set),  # e.g., {B,C}
        frozenset(ant_set | con_set),  # e.g., {B,C,D}
        frozenset(base_antecedent),  # e.g., {A,B,C}
        frozenset(base_antecedent | base_consequent),  # e.g., {A,B,C,D}
        frozenset(ant_set | base_consequent)  # e.g., {B,C,A,D}
    ]

    scenarios = []
    # Test multiple support configurations
    for rule_ant_supp in range(10, 41, 10):  # Vary antecedent support: 10, 20, 30, 40
        for rule_ant_con_supp in range(5, rule_ant_supp + 1, 5):  # Rule support <= antecedent
            for base_ant_supp in range(10, 31, 10):  # Vary base antecedent: 10, 20, 30
                for base_ant_con_supp in range(5, base_ant_supp + 1, 5):
                    # Ensure consistency: support(X ∪ Y) <= support(X)
                    supp_counts = {
                        frozenset(ant_set): rule_ant_supp,
                        frozenset(ant_set | con_set): rule_ant_con_supp,
                        frozenset(base_antecedent): base_ant_supp,
                        frozenset(base_antecedent | base_consequent): base_ant_con_supp,
                        frozenset(ant_set | base_consequent): min(rule_ant_supp, base_ant_supp)
                        # Approximate intersection
                    }
                    scenarios.append(supp_counts)
    return scenarios


# Compute support
def compute_support(itemset, counts):
    return counts.get(frozenset(itemset), 0) / total_transactions


# Compute confidence
def compute_confidence(antecedent, consequent, counts):
    ant_set = set(antecedent.replace(' ', '').split(',')) if isinstance(antecedent, str) else set(antecedent)
    con_set = set(consequent.replace(' ', '').split(',')) if isinstance(consequent, str) else set(consequent)
    rule_set = frozenset(ant_set | con_set)
    ant_set = frozenset(ant_set)

    sup_rule = compute_support(ant_set | con_set, counts)
    sup_ant = compute_support(ant_set, counts)
    return sup_rule / sup_ant if sup_ant > 0 else 0


# Evaluate if rule is prunable in ALL scenarios
def evaluate_rule_confidence(antecedent, consequent):
    ant_set = set(antecedent.replace(' ', '').split(',')) if isinstance(antecedent, str) else set(antecedent)
    con_set = set(consequent.replace(' ', '').split(',')) if isinstance(consequent, str) else set(consequent)

    # Generate support scenarios
    scenarios = generate_support_scenarios(ant_set, con_set)

    # Track if rule passes in any scenario
    passing_scenario = None
    last_support, last_confidence, last_counts = 0, 0, {}

    # Check if rule is prunable in ALL scenarios
    for counts in scenarios:
        rule_support = compute_support(ant_set | con_set, counts)
        rule_confidence = compute_confidence(antecedent, consequent, counts)

        # Store last scenario for reporting
        last_support, last_confidence, last_counts = rule_support, rule_confidence, counts

        # If rule passes in this scenario, it's not prunable
        if rule_support >= minsup and rule_confidence >= minconf:
            passing_scenario = counts
            return False, rule_support, rule_confidence, counts  # Not prunable, return passing scenario

    # If no scenario allows the rule to pass, it's prunable
    return True, last_support, last_confidence, last_counts


# Manual input loop
while True:
    rule_input = input("Enter rule (e.g., A,B,C,D->E,F) or 'quit' to exit: ")
    if rule_input.lower() == 'quit':
        break

    try:
        ant, con = rule_input.split('->')
        result, support, confidence, counts = evaluate_rule_confidence(ant, con)
        print(f"Rule {rule_input}: Support = {support:.3f}, Confidence = {confidence:.3f}, Prunable = {result}")
        print(f"Sample support counts: {counts}")
    except ValueError:
        print("Invalid format. Please use 'antecedent->consequent' (e.g., A,B,C,D->E,F)")