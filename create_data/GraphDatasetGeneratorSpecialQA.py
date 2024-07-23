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
        self.edge_radio = random.randint(
            edge_ratio_range[0]*100, edge_ratio_range[1]*100)/100

    def generate(self, graph_type):
        if graph_type == "shortest_path":
            return self._generate_shortest_path_dataset()
        elif graph_type == "graph_traversal":
            return self._generate_graph_traversal_dataset()
        elif graph_type == "tree_structure":
            return self._generate_tree_structure_dataset()
        elif graph_type == "bipartite_graph":
            return self._generate_bipartite_graph_dataset()
        elif graph_type == "max_flow":
            return self._generate_max_flow_dataset()
        elif graph_type == "graph_coloring":
            return self._generate_graph_coloring_dataset()
        elif graph_type == "hamiltonian":
            return self._generate_hamiltonian_dataset()
        elif graph_type == "tsp":
            return self._generate_tsp_dataset()
        elif graph_type == "eulerian":
            return self._generate_eulerian_dataset()
        else:
            raise ValueError(f"Unsupported graph type: {graph_type}")

    def _add_weights(self, G):
        for (u, v) in G.edges():
            G[u][v]['weight'] = random.randint(1, 5)
        return G

    def _generate_strongly_connected_digraph(self, max_edges_factor=1.5):
        while True:
            G = nx.gnm_random_graph(
                self.num_nodes, self.num_nodes * 2, directed=True)
            if nx.is_strongly_connected(G):
                if G.number_of_edges() > self.num_nodes * max_edges_factor:
                    edges_to_remove = G.number_of_edges() - int(self.num_nodes * max_edges_factor)
                    edges = list(G.edges())
                    random.shuffle(edges)
                    G.remove_edges_from(edges[:edges_to_remove])
                return self._add_weights(G)

    def _relabel_nodes(self, G):
        nodes = list(G.nodes())
        shuffled_nodes = nodes[:]
        random.shuffle(shuffled_nodes)
        mapping = {nodes[i]: shuffled_nodes[i] for i in range(len(nodes))}
        return nx.relabel_nodes(G, mapping), mapping

    def _generate_shortest_path_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.gnm_random_graph(
                self.num_nodes, self.num_nodes+self.num_nodes*self.num_nodes*self.edge_radio)
            G = self._add_weights(G)

            valid_path = False
            while not valid_path:
                source = random.choice(list(G.nodes()))
                target = random.choice(list(G.nodes()))
                if source != target and nx.has_path(G, source, target):
                    path = nx.shortest_path(G, source, target, weight='weight')
                    if len(path) > self.min_path_length:
                        valid_path = True

            dataset.append((G, source, target))
        return dataset

    def _generate_graph_traversal_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.gnm_random_graph(
                self.num_nodes, self.num_nodes + self.num_nodes*self.num_nodes*self.edge_radio)
            G = self._add_weights(G)
            start_node = random.choice(list(G.nodes()))
            dataset.append((G, start_node, _))
        return dataset

    def _generate_tree_structure_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            if self.num_nodes < 1:
                raise ValueError("Number of nodes must be at least 1.")

            G = nx.Graph()

            # Adding nodes
            for i in range(self.num_nodes):
                G.add_node(i)

            # Adding edges to form a binary tree
            for i in range(1, self.num_nodes):
                parent = (i - 1) // 2
                G.add_edge(i, parent)
            if random.random() > 0.5:
                source_node, target_node = random.sample(list(G.nodes), 2)
                G.add_edge(source_node, target_node)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset

    def _generate_bipartite_graph_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.bipartite.random_graph(
                self.num_nodes//2, self.num_nodes//2, 0.5)
            if random.random() > 0.6:
                source_node, target_node = random.sample(list(G.nodes), 2)
                G.add_edge(source_node, target_node)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset

    def _generate_max_flow_dataset(self):
        node_count = self.num_nodes
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.DiGraph()

            # Add nodes
            for i in range(node_count):
                G.add_node(i)

            # Define source and sink
            source = 0
            sink = node_count - 1

            # Add edges with random capacities
            for i in range(node_count):
                for j in range(i+1, node_count):
                    if random.random() > 0.5:  # Randomly decide to create an edge or not
                        capacity = random.randint(1, 5)
                        G.add_edge(i, j, weight=capacity)

            # Ensure source only flows out and sink only flows in
            for node in G.nodes():
                if node != source:
                    if random.random() > 0.5:
                        capacity = random.randint(1, 5)
                        G.add_edge(source, node, weight=capacity)
                if node != sink:
                    if random.random() > 0.5:
                        capacity = random.randint(1, 5)
                        G.add_edge(node, sink, weight=capacity)

            dataset.append((G, source, sink))
        return dataset

    def _generate_graph_coloring_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.gnm_random_graph(
                self.num_nodes, self.num_nodes+self.num_nodes*self.num_nodes*self.edge_radio)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset

    def _generate_hamiltonian_dataset(self):
        dataset = []
        hamiltonian_cycles = []
        for _ in range(self.num_graphs):
            if self.num_nodes < 2:
                raise ValueError("Number of nodes must be at least 2.")

            # Step 1: Create a directed cycle graph
            G = nx.DiGraph()
            nodes = list(range(self.num_nodes))
            G.add_nodes_from(nodes)
            edges = [(nodes[i], nodes[(i + 1) % self.num_nodes])
                     for i in range(self.num_nodes)]
            G.add_edges_from(edges)
            original_cycle = edges

            # Step 2: Optionally add some extra random edges
            max_possible_edges = self.num_nodes * (self.num_nodes - 1)
            edges_to_add = self.num_nodes + self.num_nodes*self.num_nodes*self.edge_radio
            added_edges = 0

            while added_edges < edges_to_add:
                u = random.randint(0, self.num_nodes - 1)
                v = random.randint(0, self.num_nodes - 1)
                if u != v and not G.has_edge(u, v):
                    G.add_edge(u, v)
                    added_edges += 1

            G = self._add_weights(G)
            G, mapping = self._relabel_nodes(G)

            # Remap the original Hamiltonian cycle to the new node labels
            remapped_cycle = [(mapping[u], mapping[v])
                              for u, v in original_cycle]
            hamiltonian_cycles.append(remapped_cycle)

            dataset.append(G)

        return dataset, hamiltonian_cycles

    def _generate_tsp_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            G = nx.complete_graph(self.num_nodes)
            G = self._add_weights(G)
            dataset.append(G)
        return dataset

    def _generate_eulerian_dataset(self):
        dataset = []
        for _ in range(self.num_graphs):
            if self.num_nodes % 2 != 0:
                self.num_nodes += 1

            G = nx.Graph()
            G.add_nodes_from(range(self.num_nodes))

            # Add edges to make the graph Eulerian
            for i in range(self.num_nodes):
                for j in range(i + 1, self.num_nodes):
                    if random.choice([True, False]):
                        G.add_edge(i, j)

            # Ensure all degrees are even
            for node in G.nodes():
                if G.degree(node) % 2 != 0:
                    while True:
                        target = random.choice(list(G.nodes()))
                        if target != node and G.degree(target) % 2 != 0:
                            G.add_edge(node, target)
                            break

            # Find Eulerian circuit
            G = self._add_weights(G)
            # eulerian_circuit = list(nx.eulerian_circuit(G))
            dataset.append(G)
        return dataset
