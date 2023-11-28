import neat
import numpy as np
import random
import os
from config import NETWORK_CONFIG_PATH, TRAINED_NETWORK_PATH, TRAINING_DATA_FILE, TRAINING_GENERATIONS

def create_training_data():
    """Generate synthetic training data"""
    # This will be replaced with real data collection later
    training_cases = []
    
    for _ in range(100):
        # Random sensor inputs (8 values)
        inputs = [random.uniform(0, 1) for _ in range(8)]
        
        # Simple rule: if any sensor is too close, turn away
        min_dist = min(inputs)
        if min_dist < 0.2:  # Too close
            # Turn left or right based on which side has more space
            left_sum = sum(inputs[:4])
            right_sum = sum(inputs[4:])
            
            if left_sum > right_sum:
                outputs = [0.7, -0.3]  # Turn right
            else:
                outputs = [-0.3, 0.7]  # Turn left
        else:
            outputs = [0.5, 0.5]  # Go straight
        
        training_cases.append((inputs, outputs))
    
    return training_cases

def load_training_data(filename):
    """Load training data from CSV file"""
    from data_collector import DataCollector
    collector = DataCollector()
    return collector.load_data(filename)

def eval_genome(genome, config, training_data):
    """Evaluate fitness of a genome"""
    network = neat.nn.FeedForwardNetwork.create(genome, config)
    
    total_error = 0.0
    correct_predictions = 0
    
    for inputs, expected_outputs in training_data:
        outputs = network.activate(inputs)
        
        # Calculate error
        error = sum((o - e) ** 2 for o, e in zip(outputs, expected_outputs))
        total_error += error
        
        # Count correct predictions (within threshold)
        if error < 0.1:
            correct_predictions += 1
    
    # Fitness based on accuracy and error
    accuracy_bonus = correct_predictions * 10
    fitness = 1000.0 / (1.0 + total_error) + accuracy_bonus
    
    return fitness

def run_training(config_path=None):
    """Run NEAT training"""
    if config_path is None:
        config_path = NETWORK_CONFIG_PATH
    
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                        neat.DefaultSpeciesSet, neat.DefaultStagnation,
                        config_path)
    
    # Create population
    population = neat.Population(config)
    
    # Add reporters
    population.add_reporter(neat.StdOutReporter(True))
    stats = neat.StatisticsReporter()
    population.add_reporter(stats)
    
    # Add checkpoint reporter
    checkpoint_file = os.path.join(checkpoint_dir, "neat-checkpoint-")
    population.add_reporter(neat.Checkpointer(10, filename_prefix=checkpoint_file))
    
    # Get training data
    if os.path.exists(TRAINING_DATA_FILE):
        print(f"Loading training data from {TRAINING_DATA_FILE}")
        training_data = load_training_data(TRAINING_DATA_FILE)
    else:
        print(f"No training data file found ({TRAINING_DATA_FILE}), using synthetic data")
        training_data = create_training_data()
    
    # Define fitness function
    def fitness_function(genomes, config):
        for genome_id, genome in genomes:
            fitness = eval_genome(genome, config, training_data)
            genome.fitness = fitness
    
    # Save checkpoint every 10 generations
    checkpoint_dir = "neat-checkpoints"
    if not os.path.exists(checkpoint_dir):
        os.makedirs(checkpoint_dir)
    
    # Run evolution
    print(f"\nStarting evolution for {TRAINING_GENERATIONS} generations...")
    print(f"Population size: {config.pop_size}")
    print(f"Training cases: {len(training_data)}\n")
    
    winner = population.run(fitness_function, TRAINING_GENERATIONS)
    
    # Save winner
    winner_network = neat.nn.FeedForwardNetwork.create(winner, config)
    
    # Save to file
    import pickle
    with open(TRAINED_NETWORK_PATH, 'wb') as f:
        pickle.dump(winner, f)
    print(f"Saved trained network to {TRAINED_NETWORK_PATH}")
    
    return winner, winner_network

if __name__ == "__main__":
    winner, network = run_training()
    print("\nTraining complete!")

