#!/usr/bin/env python3
"""Evaluate trained network performance"""

import neat
import pickle
from train_neat import load_training_data, create_training_data
import os

def evaluate_network(network_path, config_path, test_data=None):
    """Evaluate network on test data"""
    config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                       neat.DefaultSpeciesSet, neat.DefaultStagnation,
                       config_path)
    
    # Load network
    with open(network_path, 'rb') as f:
        genome = pickle.load(f)
    
    network = neat.nn.FeedForwardNetwork.create(genome, config)
    
    # Get test data
    if test_data is None:
        test_file = "training_data.csv"
        if os.path.exists(test_file):
            test_data = load_training_data(test_file)
        else:
            test_data = create_training_data()
    
    # Evaluate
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

if __name__ == "__main__":
    network_file = "trained_network.pkl"
    config_file = "config_neat.txt"
    
    if not os.path.exists(network_file):
        print(f"Error: {network_file} not found")
        print("Train the network first using train_neat.py")
    else:
        evaluate_network(network_file, config_file)

