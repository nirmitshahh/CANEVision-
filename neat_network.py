import neat
import numpy as np
import pickle

class CANENetwork:
    def __init__(self, config_path):
        self.config = neat.Config(neat.DefaultGenome, neat.DefaultReproduction,
                                 neat.DefaultSpeciesSet, neat.DefaultStagnation,
                                 config_path)
        self.network = None
        
    def create_network(self, genome, config):
        """Create a network from genome"""
        self.network = neat.nn.FeedForwardNetwork.create(genome, config)
        return self.network
    
    def predict(self, sensor_inputs):
        """Get prediction from network given sensor inputs"""
        if self.network is None:
            raise ValueError("Network not initialized")
        
        # Ensure inputs are in correct format
        if len(sensor_inputs) != 8:
            raise ValueError(f"Expected 8 inputs, got {len(sensor_inputs)}")
        
        output = self.network.activate(sensor_inputs)
        return output
    
    def load_network(self, filepath):
        """Load a trained network from file"""
        with open(filepath, 'rb') as f:
            genome = pickle.load(f)
        
        self.network = neat.nn.FeedForwardNetwork.create(genome, self.config)
        return self.network
    
    def save_network(self, genome, filepath):
        """Save a trained network to file"""
        with open(filepath, 'wb') as f:
            pickle.dump(genome, f)

