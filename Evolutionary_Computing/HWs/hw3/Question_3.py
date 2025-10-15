import numpy as np
import random
import matplotlib.pyplot as plt

POPULATION_SIZE = 100
MUTATION_RATE = 0.1
MAX_GENERATIONS = 1000
ELITISM = True

# Sudoku puzzle with 0s as empty cells
given_grid = np.array([
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
])
fixed_positions = given_grid != 0

# === Individual and Fitness ===
def generate_individual():
    individual = given_grid.copy()
    for i in range(9):
        missing = [n for n in range(1, 10) if n not in individual[i]]
        random.shuffle(missing)
        for j in range(9):
            if not fixed_positions[i][j]:
                individual[i][j] = missing.pop()
    return individual

def fitness(ind):
    score = 0
    for col in range(9):
        score += len(np.unique(ind[:, col]))
    for i in range(3):
        for j in range(3):
            block = ind[i*3:(i+1)*3, j*3:(j+1)*3].flatten()
            score += len(np.unique(block))
    return score

# === Selection ===
def rank_based_selection(pop, fits):
    sorted_pop = [x for _, x in sorted(zip(fits, pop), key=lambda p: p[0], reverse=True)]
    ranks = list(range(len(pop), 0, -1))
    total = sum(ranks)
    probs = [r/total for r in ranks]
    return random.choices(sorted_pop, weights=probs, k=len(pop))


# === Crossover ===
def one_point_crossover(p1, p2):
    point = random.randint(1, 8)
    c1 = np.vstack((p1[:point], p2[point:]))
    c2 = np.vstack((p2[:point], p1[point:]))
    return c1, c2

def uniform_crossover(p1, p2):
    c1 = p1.copy()
    c2 = p2.copy()
    for i in range(9):
        if random.random() < 0.5:
            c1[i], c2[i] = c2[i].copy(), c1[i].copy()
    return c1, c2

# === Mutation ===
def mutate(ind):
    for i in range(9):
        if random.random() < MUTATION_RATE:
            indices = [j for j in range(9) if not fixed_positions[i][j]]
            if len(indices) >= 2:
                a, b = random.sample(indices, 2)
                ind[i][a], ind[i][b] = ind[i][b], ind[i][a]
    return ind

# === GA Core ===
def run_ga(selection_fn, crossover_fn, label):
    population = [generate_individual() for _ in range(POPULATION_SIZE)]
    best_fitness_progress = []
    best_individual = None
    best_score = 0

    for gen in range(MAX_GENERATIONS):
        fits = [fitness(ind) for ind in population]
        best_idx = np.argmax(fits)
        if fits[best_idx] > best_score:
            best_score = fits[best_idx]
            best_individual = population[best_idx]

        best_fitness_progress.append(best_score)
        print(f"[{label}] Gen {gen}, Best Fitness: {best_score}")
        if best_score == 162:
            break

        new_pop = []
        selected = selection_fn(population, fits)

        if ELITISM:
            new_pop.append(best_individual)

        while len(new_pop) < POPULATION_SIZE:
            p1, p2 = random.sample(selected, 2)
            c1, c2 = crossover_fn(p1, p2)
            new_pop.append(mutate(c1))
            if len(new_pop) < POPULATION_SIZE:
                new_pop.append(mutate(c2))

        population = new_pop

    # Plot
    plt.plot(best_fitness_progress, label=label)
    return best_individual, best_score

# === Run All 2 Combinations ===
combinations = [
    ("Rank-OnePoint", rank_based_selection, one_point_crossover),
    ("Rank-Uniform", rank_based_selection, uniform_crossover),
]

results = []

for label, sel, cross in combinations:
    best_ind, best_fit = run_ga(sel, cross, label)
    results.append((label, best_fit))

plt.title("Fitness Progress for Each Method")
plt.xlabel("Generation")
plt.ylabel("Best Fitness")
plt.legend()
plt.show()

# Final summary
for label, score in results:
    print(f"{label}: Best Fitness = {score}")
