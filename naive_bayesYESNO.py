import collections
#old training data:

#training_data_rows = [
#    ['Sell', 'Sell', 'Buy', 'yes'],
#    ['Buy', 'Buy', 'Buy', 'yes'],
#    ['Buy', 'Sell', 'Sell', 'yes'],
#    ['Sell', 'Sell', 'Buy', 'yes'],
#    ['Buy', 'Sell', 'Buy', 'yes'],
#    ['Sell', 'Sell', 'Sell', 'yes'],
#    ['Sell', 'Buy', 'Sell', 'no'],
#    ['Sell', 'Buy', 'Buy', 'no'],
#    ['Sell', 'Buy', 'Sell', 'no'],
#    ['Buy', 'Sell', 'Sell', 'no'],
#]


#training_data_rows = [
#    ['forbid', 'forbid', 'allow', 'yes'],
#    ['forbid', 'forbid', 'forbid', 'yes'],
#    ['forbid', 'forbid', 'allow', 'yes'],
#    ['allow', 'forbid', 'forbid', 'yes'],
#    ['allow', 'forbid', 'allow', 'yes'],
#    ['allow', 'allow', 'forbid', 'yes'],
#    ['allow', 'allow', 'allow', 'no'],
#    ['forbid', 'allow', 'forbid', 'no'],
#    ['forbid', 'allow', 'allow', 'no'],
#    ['allow', 'forbid', 'forbid', 'no'],
#]


# --- 1. DEFINE THE TRAINING DATA AND TEST CASES ---

# Define column headers for the training data
headers = ['Goldfinger', 'Le Chiffre', 'Blofeld', 'decision?']

# Define training data as rows (each row corresponds to the headers)

training_data_rows = [
    ['red', 'red', 'blue', 'blue'],
    ['red', 'red', 'red', 'blue'],
    ['red', 'red', 'blue', 'blue'],
    ['blue', 'red', 'red', 'blue'],
    ['blue', 'red', 'blue', 'blue'],
    ['blue', 'blue', 'red', 'blue'],
    ['blue', 'blue', 'blue', 'red'],
    ['red', 'blue', 'red', 'red'],
    ['red', 'blue', 'blue', 'red'],
    ['blue', 'red', 'red', 'red'],
]



# Helper function to convert rows to dictionary format
def rows_to_dict(headers, rows):
    return [dict(zip(headers, row)) for row in rows]


# Convert training data to the required dictionary format
training_data = rows_to_dict(headers, training_data_rows)

# Define the target attribute
TARGET_ATTRIBUTE = 'decision?'

# Define test data (remains unchanged)
#test_data = [
#    {'name': 'Share A', 'conditions': {'Hunter': 'Buy', 'Meyer': 'Buy', 'Smith': 'Sell'}},
#    {'name': 'Share B', 'conditions': {'Hunter': 'Buy', 'Meyer': 'Sell', 'Smith': 'Buy'}},
#    {'name': 'Share C', 'conditions': {'Hunter': 'Sell', 'Meyer': 'Sell', 'Smith': 'Buy'}},
#    {'name': 'Share D', 'conditions': {'Hunter': 'Sell', 'Meyer': 'Buy', 'Smith': 'Buy'}},
#]
test_data = [
    {'name': 'A', 'conditions': {'Goldfinger': 'blue', 'Le Chiffre': 'blue', 'Blofeld': 'red'}},
    {'name': 'B', 'conditions': {'Goldfinger': 'blue', 'Le Chiffre': 'red', 'Blofeld': 'red'}},
    {'name': 'C', 'conditions': {'Goldfinger': 'red', 'Le Chiffre': 'red', 'Blofeld': 'red'}},
    {'name': 'D', 'conditions': {'Goldfinger': 'blue', 'Le Chiffre': 'blue', 'Blofeld': 'blue'}},
]


# --- 2. THE NAIVE BAYES CLASSIFIER LOGIC (Unchanged) ---

class NaiveBayesClassifier:
    def __init__(self):
        self.priors = {}
        self.likelihoods = {}
        self.features = []

    def train(self, data, target_attribute):
        total_records = len(data)
        self.features = [key for key in data[0].keys() if key != target_attribute]
        target_values = [row[target_attribute] for row in data]
        class_counts = collections.Counter(target_values)

        for class_val, count in class_counts.items():
            self.priors[class_val] = count / total_records

        for feature in self.features:
            self.likelihoods[feature] = {}
            for class_val in self.priors.keys():
                self.likelihoods[feature][class_val] = {}
                data_for_class = [row for row in data if row[target_attribute] == class_val]
                total_class_records = len(data_for_class)
                feature_values = [row[feature] for row in data_for_class]
                feature_counts = collections.Counter(feature_values)

                for feature_val, count in feature_counts.items():
                    if total_class_records > 0:
                        self.likelihoods[feature][class_val][feature_val] = count / total_class_records

    def predict(self, instance):
        scores = {}
        for class_val, prior_prob in self.priors.items():
            score = prior_prob
            for feature, value in instance.items():
                if value in self.likelihoods[feature][class_val]:
                    score *= self.likelihoods[feature][class_val][value]
                else:
                    score = 0
                    break
            scores[class_val] = score

        winning_class = max(scores, key=scores.get)
        return winning_class, scores


# --- 3. RUN THE CLASSIFICATION ---

classifier = NaiveBayesClassifier()
classifier.train(training_data, TARGET_ATTRIBUTE)

print("--- MODEL TRAINED ---")
print(f"Prior Probabilities (P(Class)): {classifier.priors}\n")
print("Likelihoods (P(Feature | Class)):")
for feature, values in classifier.likelihoods.items():
    print(f"  Feature '{feature}':")
    for class_val, probs in values.items():
        print(f"    For Class '{class_val}': {probs}")
print("-" * 40 + "\n")

print("--- MAKING PREDICTIONS ---")
for activity in test_data:
    prediction, scores = classifier.predict(activity['conditions'])

    print(f"Prediction for {activity['name']} ({activity['conditions']}):")
    for class_val in classifier.priors:
        print(f"  - Score('{class_val}') = {scores.get(class_val, 0):.6g}")
    print(f"  ==> Decision to buy? {prediction.upper()}\n")