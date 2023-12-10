import neat
import numpy as np
import random
import os
import csv
import pickle
from config import NETWORK_CONFIG_PATH, TRAINED_NETWORK_PATH, TRAINING_DATA_FILE, TRAINING_GENERATIONS

def create_training_data():
    training_cases = []
    for _ in range(100):
        inputs = [random.uniform(0, 1) for _ in range(8)]
        min_dist = min(inputs)
        if min_dist < 0.2:
            left_sum = sum(inputs[:4])
            right_sum = sum(inputs[4:])
            if left_sum > right_sum:
                outputs = [0.7, -0.3]
            else:
                outputs = [-0.3, 0.7]
        else:
            outputs = [0.5, 0.5]
        training_cases.append((inputs, outputs))
    return training_cases

def load_training_data(filename):
    data = []
    try:
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            next(reader)
            for row in reader:
                inputs = [float(x) for x in row[:8]]
                outputs = [float(x) for x in row[8:]]
                data.append((inputs, outputs))
    except Exception as e:
        print(f"Error loading data: {e}")
    return data

def eval_genome(genome, config, training_data):
    network = neat.nn.FeedForwardNetwork.create(genome, config)
    total_error = 0.0
    correct_predictions = 0
    
    for inputs, expected_outputs in training_data:
        outputs = network.activate(inputs)
        error = sum((o - e) ** 2 for o, e in zip(outputs, expected_outputs))
        total_error += error
        if error < 0.1:
            correct_predictions += 1
    
    accuracy_bonus = correct_predictions * 10
    fitness = 1000.0 / (1.0 + total_error) + accuracy_bonus
    return fitness

def evaluate_network(network_path, config_path, test_data=None):
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                       neat.DefaultSpeciesSet, neat.DefaultStagnation,
                       config_path)
    
    with open(network_path, 'rb') as f:
        genome = pickle.load(f)
    
    network = neat.nn.FeedForwardNetwork.create(genome, config)
    
    if test_data is None:
        if os.path.exists(TRAINING_DATA_FILE):
            test_data = load_training_data(TRAINING_DATA_FILE)
        else:
            test_data = create_training_data()
    
    total_error = 0.0
    correct = 0
    total = len(test_data)
    
    for inputs, expected in test_data:
        output = network.activate(inputs)
        error = sum((o - e) ** 2 for o, e in zip(output, expected))
        total_error += error
        if error < 0.1:
            correct += 1
    
    avg_error = total_error / total
    accuracy = (correct / total) * 100
    
    print(f"Evaluation Results:")
    print(f"  Total test cases: {total}")
    print(f"  Correct predictions: {correct}")
    print(f"  Accuracy: {accuracy:.2f}%")
    print(f"  Average error: {avg_error:.4f}")
    
    return accuracy, avg_error

def run_training(config_path=None):
    if config_path is None:
        config_path = NETWORK_CONFIG_PATH
    
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                        neat.DefaultSpeciesSet, neat.DefaultStagnation,
                        config_path)
    
    population = neat.Population(config)
    population.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    population.add_reporter(stats)
    
    checkpoint_dir = "neat-checkpoints"
    if not os.path.exists(checkpoint_dir):
        os.makedirs(checkpoint_dir)
    
    checkpoint_file = os.path.join(checkpoint_dir, "neat-checkpoint-")
    population.add_reporter(neat.Checkpointer(10, filename_prefix=checkpoint_file))
    
    if os.path.exists(TRAINING_DATA_FILE):
        print(f"Loading training data from {TRAINING_DATA_FILE}")
        training_data = load_training_data(TRAINING_DATA_FILE)
    else:
        print(f"No training data file found, using synthetic data")
        training_data = create_training_data()
    
    def fitness_function(genomes, config):
        for genome_id, genome in genomes:
            fitness = eval_genome(genome, config, training_data)
            genome.fitness = fitness
    
    print(f"\nStarting evolution for {TRAINING_GENERATIONS} generations...")
    print(f"Population size: {config.pop_size}")
    print(f"Training cases: {len(training_data)}\n")
    
    winner = population.run(fitness_function, TRAINING_GENERATIONS)
    winner_network = neat.nn.FeedForwardNetwork.create(winner, config)
    
    with open(TRAINED_NETWORK_PATH, 'wb') as f:
        pickle.dump(winner, f)
    print(f"Saved trained network to {TRAINED_NETWORK_PATH}")
    
    return winner, winner_network

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "eval":
        if os.path.exists(TRAINED_NETWORK_PATH):
            evaluate_network(TRAINED_NETWORK_PATH, NETWORK_CONFIG_PATH)
        else:
            print(f"Error: {TRAINED_NETWORK_PATH} not found")
            print("Train the network first using: python3 train_neat.py")
    else:
        winner, network = run_training()
        print("\nTraining complete!")
