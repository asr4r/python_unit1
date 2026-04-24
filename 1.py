import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load data
data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.3, random_state=42)

# Objective function
def fitness_function(learning_rate):
    clf = MLPClassifier(learning_rate_init=learning_rate, max_iter=200, random_state=42)
    clf.fit(X_train, y_train)
    return accuracy_score(y_test, clf.predict(X_test))

# Firefly Algorithm
def firefly_algorithm(n_fireflies=5, n_generations=3):
    # Initialize fireflies (learning rates)
    fireflies = np.random.uniform(0.001, 0.1, n_fireflies)
    best_accuracy = 0
    best_firefly = None
    
    for generation in range(n_generations):
        # Evaluate fitness
        fitness_scores = [fitness_function(f) for f in fireflies]
        
        # Update best
        for i, score in enumerate(fitness_scores):
            if score > best_accuracy:
                best_accuracy = score
                best_firefly = fireflies[i]
        
        # Move fireflies
        for i in range(n_fireflies):
            if fitness_scores[i] < best_accuracy:
                # Move towards best firefly with randomization
                fireflies[i] += 0.1 * (best_firefly - fireflies[i]) * np.random.rand()
                
    return best_firefly, best_accuracy

best_lr, best_acc = firefly_algorithm()
print(f"Best Learning Rate: {best_lr}, Accuracy: {best_acc}")   
