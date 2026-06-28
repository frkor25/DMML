# 🔧 Hovedindstilling: hvilken kolonne er den vi vil forudsige?
# target_key = "Diagnosis"
target_key = "Allow"

# 🔹 Træningsdata (patienter med symptomer og deres diagnose)

"""
 data = [
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""},
    {"": "", "": "", "": "", "": ""}
]
   
"""

data = [
    {"Olsen": "forbid", "Frandsen": "forbid", "Jensen": "allow", "Allow": "yes"},
    {"Olsen": "forbid", "Frandsen": "forbid", "Jensen": "forbid", "Allow": "yes"},
    {"Olsen": "forbid", "Frandsen": "forbid", "Jensen": "allow", "Allow": "yes"},
    {"Olsen": "allow", "Frandsen": "forbid", "Jensen": "forbid", "Allow": "yes"},
    {"Olsen": "allow", "Frandsen": "forbid", "Jensen": "allow", "Allow": "yes"},
    {"Olsen": "allow", "Frandsen": "allow", "Jensen": "forbid", "Allow": "yes"},
    {"Olsen": "allow", "Frandsen": "allow", "Jensen": "allow", "Allow": "no"},
    {"Olsen": "forbid", "Frandsen": "allow", "Jensen": "forbid", "Allow": "no"},
    {"Olsen": "forbid", "Frandsen": "allow", "Jensen": "allow", "Allow": "no"},
    {"Olsen": "allow", "Frandsen": "forbid", "Jensen": "forbid", "Allow": "no"},
]


# 🔹 Hjælpefunktioner
def get_classes(data):
    return sorted(set(d[target_key] for d in data))


def get_possible_values(data, feature):
    return sorted(set(d[feature] for d in data))


# 🔹 Udskriv betingede sandsynligheder
def compute_all_conditional_probs(data):
    features = [f for f in data[0] if f != target_key]
    classes = get_classes(data)

    print("\n🔍 Betingede sandsynligheder:\n")
    for feature in features:
        values = get_possible_values(data, feature)
        print(f"Feature: {feature}")
        for c in classes:
            total = sum(1 for d in data if d[target_key] == c)
            print(f"  Givet {target_key} = {c}:")
            for v in values:
                count = sum(1 for d in data if d[target_key] == c and d[feature] == v)
                prob = count / total if total > 0 else 0
                print(f"    P({feature}={v} | {target_key}={c}) = {prob:.3f}")
        print()


# 🔹 Klassificér et scenarie
def classify(scenario, data):
    classes = get_classes(data)
    features = [f for f in data[0] if f != target_key]

    assert all(
        f in features for f in scenario
    ), "Feature mismatch mellem scenario og data"

    total = len(data)
    class_probs = {
        c: sum(1 for d in data if d[target_key] == c) / total for c in classes
    }

    scores = {}
    for c in classes:
        prob = class_probs[c]
        for feature in features:
            value = scenario[feature]
            count = sum(1 for d in data if d[target_key] == c and d[feature] == value)
            total_c = sum(1 for d in data if d[target_key] == c)
            cond_prob = count / total_c if total_c > 0 else 0
            prob *= cond_prob
        scores[c] = prob

    predicted = max(scores, key=scores.get)
    print(f"{scenario} ➤ Klassificeres som: {predicted.upper()}")
    print(f"  Sandsynligheder: {scores}")
    return predicted


# 🔹 Eksempel-scenarier
# scenarios = {
#    "Patient A": {"Fever": "yes", "Cough": "yes", "Fatigue": "yes"},
#    "Patient B": {"Fever": "no", "Cough": "no", "Fatigue": "yes"},
#    "Patient C": {"Fever": "yes", "Cough": "no", "Fatigue": "no"},
#    "Patient D": {"Fever": "no", "Cough": "yes", "Fatigue": "no"},
# }
"""
scenarios = {
"A": {"": "", "": "", "": ""},
"B": {"": "", "": "", "": ""},
"C": {"": "", "": "", "": ""},
"D": {"": "", "": "", "": ""},
}
"""

scenarios = {
   
    "Activity A": {"Olsen": "allow", "Frandsen": "allow", "Jensen": "forbid"},
    "Activity B": {"Olsen": "allow", "Frandsen": "forbid", "Jensen": "forbid"},
    "Activity C": {"Olsen": "forbid", "Frandsen": "forbid", "Jensen": "forbid"},
    "Activity D": {"Olsen": "allow", "Frandsen": "allow", "Jensen": "allow"},
}


# 🔹 Kør scriptet
if __name__ == "__main__":
    compute_all_conditional_probs(data)

    print("\n🧠 Klassifikation af scenarier:\n")
    for name, scenario in scenarios.items():
        print(f"⏳ Klassificerer {name}:")
        classify(scenario, data)
        print()
