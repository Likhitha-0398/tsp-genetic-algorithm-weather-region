import random
import math

# City coordinates
cities = {
    'A': (100, 300), 'B': (200, 130), 'C': (300, 500), 'D': (500, 390),
    'E': (700, 300), 'F': (900, 600), 'G': (800, 950), 'H': (600, 560),
    'I': (350, 550), 'J': (270, 350)
}

# Compute Euclidean distance between two cities
def calculate_distance(city1, city2):
    x1, y1 = cities[city1]
    x2, y2 = cities[city2]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

# Compute total route distance
def evaluate_route(route):
    return sum(calculate_distance(route[i], route[i+1]) for i in range(len(route)-1)) + calculate_distance(route[-1], route[0])

# Create initial population
def generate_population(size):
    return [random.sample(list(cities.keys())[1:], len(cities)-1) for _ in range(size)]

# Fitness function (inverse of total distance)
def fitness(individual):
    route = ['A'] + individual + ['A']
    return 1 / evaluate_route(route)

# Select the best individuals using tournament selection
def tournament_selection(population, tournament_size):
    return max(random.sample(population, tournament_size), key=fitness)

# Perform ordered crossover
def crossover(parent1, parent2):
    start, end = sorted(random.sample(range(len(parent1)), 2))
    child = parent1[start:end] + [city for city in parent2 if city not in parent1[start:end]]
    return child

# Apply mutation by swapping two cities
def mutate(individual, mutation_rate):
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(individual)), 2)
        individual[i], individual[j] = individual[j], individual[i]
    return individual

# Genetic algorithm execution
def genetic_algorithm(pop_size, generations, mutation_rate, tournament_size):
    population = generate_population(pop_size)

    for _ in range(generations):
        new_population = [max(population, key=fitness)]
        while len(new_population) < pop_size:
            parent1 = tournament_selection(population, tournament_size)
            parent2 = tournament_selection(population, tournament_size)
            child = crossover(parent1, parent2)
            child = mutate(child, mutation_rate)
            new_population.append(child)
        population = new_population

    best_route = ['A'] + max(population, key=fitness) + ['A']
    return best_route, evaluate_route(best_route)

# Running the algorithm
optimal_route, optimal_distance = genetic_algorithm(100, 1000, 0.02, 5)
print("Optimal Route:", " -> ".join(optimal_route))
print("Shortest Distance:", round(optimal_distance, 2))
