# bayes_optimal.py

# 1. Define the posterior weights of each classifier
priors = {"h1": 0.3, "h2": 0.1, "h3": 0.6}

# 2. For each test instance, store each classifier's P(+|h_i) and P(-|h_i)
#    (they should sum to 1 for each (o, h_i))
predictions = {
    "o1": {
        "h1": {"+": 0.6, "-": 0.4},
        "h2": {"+": 0.2, "-": 0.8},
        "h3": {"+": 0.5, "-": 0.5},
    },
    "o2": {
        "h1": {"+": 0.8, "-": 0.2},
        "h2": {"+": 0.6, "-": 0.4},
        "h3": {"+": 0.5, "-": 0.5},
    },
    "o3": {
        "h1": {"+": 0.6, "-": 0.4},
        "h2": {"+": 0.8, "-": 0.2},
        "h3": {"+": 0.4, "-": 0.6},
    },
}

# 3. Compute P(+|o,D) = sum_i P(+|o,h_i) * P(h_i|D)
#    and    P(-|o,D) = sum_i P(-|o,h_i) * P(h_i|D)
results = {}
for o, class_preds in predictions.items():
    p_plus = sum(class_preds[h]["+"] * priors[h] for h in priors)
    p_minus = sum(class_preds[h]["-"] * priors[h] for h in priors)
    # (they should already sum to 1, but we can normalize to guard against rounding)
    Z = p_plus + p_minus
    results[o] = {"+": p_plus / Z, "-": p_minus / Z}

# 4. Print out the Bayes‐optimal probabilities
for o, probs in results.items():
    print(f"{o}: P(+|o,D) = {probs['+']:.3f}, P(-|o,D) = {probs['-']:.3f}")
