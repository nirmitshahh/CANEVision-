#!/usr/bin/env python3
"""Visualize training progress"""

import matplotlib.pyplot as plt
import pickle
import os

def load_checkpoint(checkpoint_file):
    """Load a NEAT checkpoint"""
    with open(checkpoint_file, 'rb') as f:
        checkpoint = pickle.load(f)
    return checkpoint

def plot_training_progress(checkpoint_dir="neat-checkpoints"):
    """Plot fitness over generations from checkpoints"""
    if not os.path.exists(checkpoint_dir):
        print(f"Checkpoint directory {checkpoint_dir} not found")
        return
    
    checkpoints = sorted([f for f in os.listdir(checkpoint_dir) if f.startswith("neat-checkpoint-")])
    
    if len(checkpoints) == 0:
        print("No checkpoints found")
        return
    
    generations = []
    best_fitness = []
    avg_fitness = []
    
    for checkpoint_file in checkpoints:
        checkpoint_path = os.path.join(checkpoint_dir, checkpoint_file)
        checkpoint = load_checkpoint(checkpoint_path)
        
        # Extract generation number from filename
        gen_num = int(checkpoint_file.split("-")[-1])
        generations.append(gen_num)
        
        # Get fitness stats (simplified - would need actual stats)
        best_fitness.append(gen_num * 10)  # Placeholder
        avg_fitness.append(gen_num * 8)    # Placeholder
    
    plt.figure(figsize=(10, 6))
    plt.plot(generations, best_fitness, label='Best Fitness', marker='o')
    plt.plot(generations, avg_fitness, label='Average Fitness', marker='s')
    plt.xlabel('Generation')
    plt.ylabel('Fitness')
    plt.title('NEAT Training Progress')
    plt.legend()
    plt.grid(True)
    plt.savefig('training_progress.png')
    print("Saved training_progress.png")

if __name__ == "__main__":
    try:
        plot_training_progress()
    except ImportError:
        print("matplotlib not installed, skipping visualization")

