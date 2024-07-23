import networkx as nx
import random
import json
import networkx as nx
import random
import json
from pathlib import Path
import matplotlib.pyplot as plt


class GraphDatasetGenerator:
    def __init__(self, num_graphs, num_nodes, min_path_length=3, edge_ratio_range=(0.05, 0.10)):
        self.num_graphs = num_graphs
        self.num_nodes = num_nodes
        self.min_path_length = min_path_length
        self.edge_ratio_range = edge_ratio_range

    def generate(self, graph_type):
        if graph_type == "shortest_path":
            return self._generate_shortest_path_dataset()
        else:
            raise ValueError(f"Unsupported graph type: {graph_type}")

    def _add_weights(self, G):
        for (u, v) in G.edges():
            G[u][v]['weight'] = random.randint(1, 5)
        return G

    def _generate_shortest_path_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            value = random.random()
            if value < 0.3:
                G = nx.random_tree(n=self.num_nodes)
            elif value < 0.6:
                edge_radio = random.randint(
                    self.edge_ratio_range[0]*1000, self.edge_ratio_range[1]*1000)/1000
                G1 = nx.gnm_random_graph(
                    n=self.num_nodes//2, m=self.num_nodes+self.num_nodes*self.num_nodes*edge_radio//2)
                G2 = nx.gnm_random_graph(
                    n=self.num_nodes//2, m=self.num_nodes+self.num_nodes*self.num_nodes*edge_radio//2)

                G = nx.disjoint_union(G1, G2)

            else:
                edge_radio = random.randint(
                    self.edge_ratio_range[0]*1000, self.edge_ratio_range[1]*1000)/1000
                G = nx.gnm_random_graph(
                    self.num_nodes, self.num_nodes+self.num_nodes*self.num_nodes*edge_radio)
            G = self._add_weights(G)

            dataset.append(G)
        return dataset
