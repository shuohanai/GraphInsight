import networkx as nx
import random
from pathlib import Path
import matplotlib.pyplot as plt

class GraphDatasetGenerator:
    """Generate graph datasets for different analysis tasks."""
    
    def __init__(self, num_graphs, num_nodes, min_path_length=3, edge_ratio_range=(0.05, 0.10)):
        """Initialize the graph dataset generator.
        
        Args:
            num_graphs: Number of graphs to generate
            num_nodes: Number of nodes in each graph
            min_path_length: Minimum path length for shortest path tasks
            edge_ratio_range: Range for edge-to-node ratio
        """
        self.num_graphs = num_graphs
        self.num_nodes = num_nodes
        self.min_path_length = min_path_length
        self.edge_ratio_range = edge_ratio_range
        self.edge_ratio = random.uniform(edge_ratio_range[0], edge_ratio_range[1])

    def generate(self, graph_type="random"):
        """Generate graphs based on specified type.
        
        Args:
            graph_type: Type of graph to generate
        
        Returns:
            List of generated graph objects
        """
        if graph_type == "random":
            return self._generate_random_dataset()
        elif graph_type == "connected":
            return self._generate_connected_dataset()
        elif graph_type == "tree":
            return self._generate_tree_dataset()
        else:
            raise ValueError(f"Unsupported graph type: {graph_type}")

    def _add_weights(self, G):
        """Add random weights to graph edges."""
        for (u, v) in G.edges():
            G[u][v]['weight'] = random.randint(1, 10)
        return G

    def _generate_random_dataset(self):
        """Generate a dataset of random graphs."""
        dataset = []
        for _ in range(self.num_graphs):
            edge_count = int(self.num_nodes + self.num_nodes * self.num_nodes * self.edge_ratio)
            G = nx.gnm_random_graph(self.num_nodes, edge_count)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset

    def _generate_connected_dataset(self):
        """Generate a dataset of connected graphs."""
        dataset = []
        for _ in range(self.num_graphs):
            while True:
                edge_count = int(self.num_nodes + self.num_nodes * self.num_nodes * self.edge_ratio)
                G = nx.gnm_random_graph(self.num_nodes, edge_count)
                if nx.is_connected(G):
                    G = self._add_weights(G)
                    dataset.append(G)
                    break
        return dataset

    def _generate_tree_dataset(self):
        """Generate a dataset of tree graphs."""
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.random_tree(n=self.num_nodes)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset