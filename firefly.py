import numpy as np
import matplotlib.pyplot as plt

def objective_function(x):
    # Objective function
    return np.sum(x**2)

def firefly_algorithm(
    num_fireflies=20, # Number of fireflies in the population
    dimensions=2, # Number of dimensions of the problem or number of variables
    alpha_initial=0.5, # Initial randomness factor
    beta0=1.0, # Initial attractiveness factor
    gamma=1.0, # Attractiveness decay factor with distance
    max_iter=100, # Maximum number of iterations for the algorithm
    lower_bound=-5, # Lower bound for each variable's dimension
    upper_bound=5
):
    # Initialize fireflies randomly within the specified bounds
    population = np.random.uniform(lower_bound, upper_bound, (num_fireflies, dimensions))
    # Calculate initial brightness (quality) of each firefly
    fitness = np.array([objective_function(ind) for ind in population])

    # Store history for plotting convergence
    best_fit_history = []
    best_solution_history = []

    print("Starting Firefly Algorithm...\n")

    # Main loop of the algorithm
    for t in range(max_iter):
        alpha = alpha_initial # Note: alpha is typically decreased over iterations, this implementation keeps it constant. A common approach is alpha = alpha_initial * (decay_rate ** t)
        # Movement of fireflies
        for i in range(num_fireflies):
            for j in range(num_fireflies):
                # If firefly j is brighter than firefly i
                if fitness[j] < fitness[i]:
                    # Calculate distance between fireflies i and j
                    r = np.linalg.norm(population[i] - population[j])
                    # Calculate attractiveness (beta) based on distance
                    beta = beta0 * np.exp(-gamma * r**2)
                    # Calculate movement step
                    # The step combines attractiveness towards the brighter firefly j and a random component
                    step = beta * (population[j] - population[i]) + alpha * (np.random.rand(dimensions) - 0.5)
                    # Update the position of firefly i
                    population[i] += step
                    # Clip position to stay within bounds (optional but good practice)
                    population[i] = np.clip(population[i], lower_bound, upper_bound)

        # After completing all inner loops, re-evaluate fitness and store the best found so far
        fitness = np.array([objective_function(ind) for ind in population])
        best_current_index = np.argmin(fitness)
        best_fit_history.append(fitness[best_current_index])
        best_solution_history.append(population[best_current_index].copy())

    print("\nFirefly Algorithm finished successfully! ✅\n")

    # Final results
    final_best_solution = best_solution_history[-1]
    final_best_value = best_fit_history[-1]

    print(f"Final best solution: {final_best_solution}")
    print(f"Optimal objective function value: {final_best_value:.6f}")

    # Plotting the convergence graph
    plt.figure(figsize=(10, 5))
    plt.plot(best_fit_history, marker='o', linestyle='-', color='dodgerblue', markersize=4)
    plt.title("Firefly Algorithm Convergence Plot (Objective Value over Iterations)")
    plt.xlabel("Iteration")
    plt.ylabel("Best Objective Function Value")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

    return final_best_solution, final_best_value

# Example execution of the algorithm with custom parameters
best_solution, best_value = firefly_algorithm(
    num_fireflies=30,
    dimensions=2,
    alpha_initial=0.4,
    gamma=0.7,
    max_iter=50,
    lower_bound=-10,
    upper_bound=10
)
