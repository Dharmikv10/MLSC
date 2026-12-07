
import random

# 1. Fitness function
def fitness(x):
    return x * x

# 2. Initial population
pop = [2, 5, 8, 10, 15]

# 3. Genetic Algorithm
for i in range(10):

    # Selection
    pop.sort(key=fitness, reverse=True)
    p1, p2 = pop[0], pop[1]

    # Crossover
    child = (p1 + p2) // 2

    # Mutation
    if random.random() < 0.2:
        child = random.randint(1, 20)

    # Replacement
    pop[-1] = child

# 4. Find best solution
best = max(pop, key=fitness)

# 5. Display results
print("Best Solution:", best)
print("Best Fitness:", fitness(best))
