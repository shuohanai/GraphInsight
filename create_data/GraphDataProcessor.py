import networkx as nx
import random
import json
import networkx as nx
import random
import json
from pathlib import Path
import matplotlib.pyplot as plt
MAX_N = 3


def tsp_nearest_neighbor(G, start_node=0):
    nodes = list(G.nodes)
    path = [start_node]
    visited = set(path)

    current_node = start_node
    while len(visited) < len(nodes):
        next_node = min((node for node in nodes if node not in visited),
                        key=lambda node: G[current_node][node]['weight'])
        path.append(next_node)
        visited.add(next_node)
        current_node = next_node

    path.append(start_node)  # 回到起点
    length = sum(G[path[i]][path[i + 1]]['weight']
                 for i in range(len(path) - 1))
    return path, length


class GraphDataProcessor:
    def __init__(self, dataset, hamiltonian_cycles, graph_name):
        self.dataset = dataset
        self.hamiltonian_cycles = hamiltonian_cycles
        self.graph_name = graph_name
        self.graph_processors = {
            "Shortest Path Graph": self.process_shortest_path_dataset,
            "Max Flow Graph": self.process_max_flow_dataset,
            "Graph Traversal Graph": self.process_graph_traversal_dataset,
            "Tree Structure Graph": self.process_tree_structure_dataset,
            "Bipartite Graph": self.process_bipartite_graph_dataset,
            "Graph Coloring": self.process_graph_coloring_dataset,
            "Hamiltonian Graph": self.process_hamiltonian_dataset,
            "TSP Graph": self.process_tsp_dataset,
            "Eulerian Graph": self.process_eulerian_dataset,
        }

    def graph_to_text(self):
        text_data = []
        for i, graph_info in enumerate(self.dataset):
            if isinstance(graph_info, nx.Graph):
                G = graph_info
            elif isinstance(graph_info, tuple):
                G, _, _ = graph_info
            else:
                raise ValueError("Dataset must contain networkx graph objects")

            edges = list(G.edges(data=True))
            degrees = dict(G.degree())
            exist_cycle = len(nx.cycle_basis(G)) > 0
            is_tree = nx.is_tree(G) if not nx.is_directed(G) else False
            is_connected = nx.is_connected(
                G.to_undirected()) if nx.is_directed(G) else nx.is_connected(G)
            components = [list(component) for component in nx.connected_components(G.to_undirected(
            ))] if nx.is_directed(G) else [list(component) for component in nx.connected_components(G)]
            avg_degree = sum(dict(G.degree()).values()) / G.number_of_nodes()
            diameter = nx.diameter(
                G.to_undirected()) if is_connected else 'undefined'
            radius = nx.radius(
                G.to_undirected()) if is_connected else 'undefined'
            # adjacency_matrix = nx.adjacency_matrix(G).todense().tolist()

            graph_type = "directed" if nx.is_directed(G) else "undirected"
            edge_descriptions = [
                f"From node {u} to node {v}, distance is {data['weight']}" for u, v, data in edges]
            graph_description = f"This is a {graph_type} graph with the following edges:\n" + "\n".join(
                edge_descriptions)
            random.shuffle(edge_descriptions)
            random_graph_description = f"This is a {graph_type} graph with the following edges:\n" + "\n".join(
                edge_descriptions)

            structure_qa = {
                "node_number": {
                    "Q": "How many nodes in this graph?",
                    "A": G.number_of_nodes(),
                    "related_nodes": list(G.nodes),
                    "related_edges": None,
                    "type": "node_number"
                },
                "is_connected": {
                    "Q": "Is this graph a connected graph?",
                    "A": "Yes" if is_connected else "No",
                    "related_nodes": None,
                    "related_edges": None,
                    "type": "is_connected"
                },
                # "similarity": {
                #    "Q": "What are the triplets in this graph?",
                #    "A": [(u, v, data["weight"]) for u, v, data in #edges],
                #    "related_nodes": None,
                #    "related_edges": None,
                #    "type": "similarity"
                # },
                "exist_cycle": {
                    "Q": "Does this graph contain a cycle?",
                    "A": "Yes" if exist_cycle else "No",
                    "related_nodes": None,
                    "related_edges": None,
                    "type": "exist_cycle"
                },
                "max_weight": {
                    "Q": "What is the maximum weight of the edges in this graph?",
                    "A": max(data["weight"] for u, v, data in edges),
                    "related_nodes": None,
                    "related_edges": None,
                    "type": "max_weight"
                },
                "max_n_degree_node": {
                    "Q": f"What are the nodes with the top {MAX_N} highest degrees in this graph?",
                    "A": sorted([(node, degree) for node, degree in degrees.items()], key=lambda x: x[1], reverse=True)[:MAX_N],
                    "related_nodes": [node for node, degree in sorted([(node, degree) for node, degree in degrees.items()], key=lambda x: x[1], reverse=True)[:MAX_N]],
                    "related_edges": None,
                    "type": "max_n_degree_node"
                }
            }

            local_qa = {
                "direct_connection": self.direct_connection(G, list(G.nodes)),
                "node_degree": self.node_degree(G, list(G.nodes)),
                # "sum_of_degrees": self.sum_of_degrees(G, list(G.nodes)),
                "is_leaf_node": self.is_leaf_node(G, list(G.nodes)),
                "is_even_degree": self.is_even_degree(G, list(G.nodes)),
                "neighbor_nodes": self.neighbor_nodes(G, list(G.nodes)),
                "common_neighbors": self.common_neighbors(G, list(G.nodes)),
                "degree_vs": self.degree_vs(G, list(G.nodes)),
                "edge_weight": self.edge_weight(G, list(G.nodes))
            }

            complex_qa = {
                "find_all_connected_edges": self.find_all_connected_edges(G, random.choice(list(G.edges))),
                "is_complete_subgraph": self.is_complete_subgraph(G, random.sample(list(G.nodes), min(3, G.number_of_nodes()))),
                "find_highest_degree_neighbor_of_neighbors": self.find_highest_degree_neighbor_of_neighbors(G, random.choice(list(G.nodes))),
                "find_third_order_neighbors": self.find_third_order_neighbors(G, random.choice(list(G.nodes))),
                "find_direct_neighbors_of_specified_node": self.find_direct_neighbors_of_specified_node(G, random.choice(list(G.nodes)), random.choice(list(G.nodes))),
                "find_connected_neighbor_pairs": self.find_connected_neighbor_pairs(G, random.choice(list(G.nodes))),
                "find_triangles": self.find_triangles(G, random.choice(list(G.nodes))),
                "find_common_neighbors_of_edge_nodes": self.find_common_neighbors_of_edge_nodes(G, random.choice(list(G.edges)))
            }

            # if not nx.is_directed(G):
            #    local_qa["common_neighbors"] = self.common_neighbors(
            #        G, list(G.nodes))

            # special_qa = self.graph_processors[self.graph_name](i)

            text_graph = {
                "nodes": list(G.nodes),
                "edges": [{"source": u, "target": v, "attributes": data['weight']} for u, v, data in edges],
                "params": [],
                "node_count": G.number_of_nodes(),
                "edge_count": G.number_of_edges(),
                "is_directed": nx.is_directed(G),
                "is_tree": is_tree,
                "is_connected": is_connected,
                "exist_cycle": exist_cycle,
                "components": components,
                "graph_name": self.graph_name,
                "average_degree": avg_degree,
                "diameter": diameter,
                "radius": radius,
                # "adjacency_matrix": adjacency_matrix,
                "graph_description": graph_description,
                "random_graph_description": random_graph_description,
                "hamiltonian_cycle": self.hamiltonian_cycles[i] if self.hamiltonian_cycles else None,
                "euler_cycle": nx.is_eulerian(G),
                "QA": {
                    "structure_qa": structure_qa,
                    "local_qa": local_qa,
                    # "special_qa": special_qa
                }
            }
            text_data.append(text_graph)
        return text_data

    def direct_connection(self, G, nodes):
        u, v = random.sample(nodes, 2)
        has_connection = G.has_edge(u, v)
        question = f"Is there a direct connection between node {u} and node {v}? List the answers after \"A\" in the format of 'Yes' or 'No'."
        answer = "Yes" if has_connection else "No"
        return {"Q": question, "A": answer, "related_nodes": [u, v], "related_edges": None, "type": "direct_connection"}

    def node_degree(self, G, nodes):
        node = random.choice(nodes)
        degree = G.degree(node)
        question = f"What is the degree of node {node}? Provides the answer directly in numeric format."
        answer = degree
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": None, "type": "node_degree"}

    def sum_of_degrees(self, G, nodes):
        selected_nodes = random.sample(nodes, min(3, len(nodes)))
        sum_degrees = sum(G.degree(node) for node in selected_nodes)
        question = f"What is the sum of the degrees of nodes {selected_nodes}? Provides the answer directly in numeric format."
        answer = sum_degrees
        return {"Q": question, "A": answer, "related_nodes": selected_nodes, "related_edges": None, "type": "sum_of_degrees"}

    def common_neighbors(self, G, nodes):
        u, v = random.sample(nodes, 2)
        common = sorted(nx.common_neighbors(G, u, v))
        question = f"Do nodes {u} and {v} have any common neighbors? List the answers after \"A:\" in the format of 'Yes' or 'No'."
        answer = "Yes, is {}.".format(common[0]) if common else "No."
        return {"Q": question, "A": answer, "related_nodes": [u, v], "related_edges": None, "type": "common_neighbors"}

    def is_leaf_node(self, G, nodes):
        node = random.choice(nodes)
        is_leaf = G.degree(node) == 1
        question = f"Is node {node} a leaf node? List the answers after \"A:\" in the format of 'Yes' or 'No'."
        answer = "Yes" if is_leaf else "No"
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": None, "type": "is_leaf_node"}

    def is_even_degree(self, G, nodes):
        node = random.choice(nodes)
        even_degree = G.degree(node) % 2 == 0
        question = f"Does node {node} have an even degree? List the answers after \"A:\" in the format of 'Yes' or 'No'."
        answer = "Yes" if even_degree else "No"
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": None, "type": "is_even_degree"}

    def neighbor_nodes(self, G, nodes):
        node = random.choice(nodes)
        neighbors = list(G.neighbors(node))
        question = f"Who are the neighbors of node {node}? List the answers in the format of '[1, 2, ...]'."
        answer = neighbors
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": None, "type": "neighbor_nodes"}

    def degree_vs(self, G, nodes):
        node1, node2 = random.sample(nodes, 2)
        degree1 = G.degree(node1)
        degree2 = G.degree(node2)
        question = f"Is the degree of node {node1} greater than the degree of node {node2}?  List the answers after \"A:\" in the format of 'Yes' or 'No'."
        answer = "Y" if degree1 > degree2 else "N"
        return {"Q": question, "A": answer, "related_nodes": [node1, node2], "related_edges": None, "type": "degree_vs"}

    def edge_weight(self, G, nodes):
        edges = list(G.edges(data=True))
        u, v, weight = random.choice(edges)

        question = f"What is the weight of the edge between node {u} and node {v}? Provide the answer directly in numeric format."
        weight = weight["weight"]
        answer = weight
        return {"Q": question, "A": answer, "related_nodes": [u, v], "related_edges": [(u, v, weight)], "type": "edge_weight"}
    
    def find_all_connected_edges(self, G, edge):
        u, v = edge
        connected_edges = list(G.edges(u)) + list(G.edges(v))
        question = f"Given the edge {edge}, find all edges connected to it. List the answers in the format of '[(1, 2), (3, 4), ...]'."
        answer = connected_edges
        return {"Q": question, "A": answer, "related_nodes": [u, v], "related_edges": connected_edges, "type": "find_all_connected_edges"}

#######################
    def is_complete_subgraph(self, G, nodes):
        is_complete = all(G.has_edge(u, v) for u in nodes for v in nodes if u != v)
        question = f"Given the nodes {nodes}, determine if they form a complete subgraph. List the answer directly in the format of 'Yes' or 'No'."
        answer = "Yes" if is_complete else "No"
        return {"Q": question, "A": answer, "related_nodes": nodes, "related_edges": None, "type": "is_complete_subgraph"}

#############
    def find_highest_degree_neighbor_of_neighbors(self, G, node):
        neighbors = set(G.neighbors(node))
        neighbor_of_neighbors = [n for neighbor in neighbors for n in G.neighbors(neighbor) if n != node]
        highest_degree_node = max(neighbor_of_neighbors, key=G.degree, default=None)
        question = f"Given the node {node}, find the neighbor's neighbor with the highest degree. List the answer directly as the node id."
        answer = highest_degree_node
        return {"Q": question, "A": answer, "related_nodes": [node] + list(neighbors), "related_edges": None, "type": "find_highest_degree_neighbor_of_neighbors"}

#############
    def find_third_order_neighbors(self, G, node):
        first_order = set(G.neighbors(node))
        second_order = set(n for neighbor in first_order for n in G.neighbors(neighbor))
        third_order = set(n for neighbor in second_order for n in G.neighbors(neighbor))
        question = f"Given the node {node}, find all its third-order neighbors. List the answers in the format of '[1, 2, ...]'."
        answer = list(third_order)
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": None, "type": "find_third_order_neighbors"}


    def find_direct_neighbors_of_specified_node(self, G, node, specified_node):
        neighbors = set(G.neighbors(node))
        direct_neighbors = [n for n in neighbors if G.has_edge(n, specified_node)]
        question = f"Given the node {node}, find its neighbors that are directly connected to node {specified_node}. List the answers in the format of '[1, 2, ...]'."
        answer = direct_neighbors
        return {"Q": question, "A": answer, "related_nodes": [node, specified_node], "related_edges": None, "type": "find_direct_neighbors_of_specified_node"}

    def find_connected_neighbor_pairs(self, G, node):
        neighbors = set(G.neighbors(node))
        connected_pairs = [(u, v) for u in neighbors for v in neighbors if u != v and G.has_edge(u, v)]
        question = f"Given the node {node}, find all connected pairs among its neighbors. List the answers in the format of '[(1, 2), (3, 4), ...]'."
        answer = connected_pairs
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": connected_pairs, "type": "find_connected_neighbor_pairs"}

#################
    def find_triangles(self, G, node):
        neighbors = set(G.neighbors(node))
        triangles = [(node, u, v) for u in neighbors for v in neighbors if u != v and G.has_edge(u, v)]
        question = f"Given the node {node}, find all triangles (three nodes mutually connected) it forms with its neighbors. List the answers in the format of '[(1, 2, 3), (4, 5, 6), ...]'."
        answer = triangles
        return {"Q": question, "A": answer, "related_nodes": [node], "related_edges": triangles, "type": "find_triangles"}

    def find_common_neighbors_of_edge_nodes(self, G, edge):
        u, v = edge
        common_neighbors = list(nx.common_neighbors(G, u, v))
        question = f"Given the edge {edge}, find all common neighbors of its two end nodes. List the answers in the format of '[1, 2, ...]'."
        answer = common_neighbors
        return {"Q": question, "A": answer, "related_nodes": [u, v], "related_edges": None, "type": "find_common_neighbors_of_edge_nodes"}
    
    def process_shortest_path_dataset(self, i):
        G, source, target = self.dataset[i]
        try:
            length, path = nx.single_source_dijkstra(G, source, target)
            question = f"What is the shortest path from node {source} to node {target}? How long is it?"
            answer = f"The shortest path is {path} with length {length}."
        except nx.NetworkXNoPath:
            question = f"What is the shortest path from node {source} to node {target}? How long is it?"
            answer = "There is no path between the given nodes."
        return {"Q": question, "A": answer, "related_nodes": [source, target], "related_edges": None, "type": "Shortest Path Graph"}

    def process_max_flow_dataset(self, i):
        G, source, target = self.dataset[i]
        flow_value, flow_dict = nx.maximum_flow(
            G, source, target, capacity='weight')
        flow_paths = [(u, v, flow_dict[u][v])
                      for u in flow_dict for v in flow_dict[u] if flow_dict[u][v] > 0]
        question = f"What is the maximum flow from node {source} to node {target}?"
        answer = f"The maximum flow is {flow_value}. The flow paths are {flow_paths}."
        return {"Q": question, "A": answer, "related_nodes": [source, target], "related_edges": None, "type": "Max Flow Graph"}

    def process_graph_traversal_dataset(self, i):
        G, start_node, _ = self.dataset[i]
        start_node = 0
        bfs_edge = list(nx.bfs_edges(G, start_node))
        bfs_sequence = [start_node] + [v for u, v in bfs_edge]
        sequence = [v for u, v in bfs_edge]
        random.shuffle(sequence)
        A_sequence = [start_node] + sequence
        random.shuffle(sequence)
        C_sequence = [start_node] + sequence
        random.shuffle(sequence)
        D_sequence = [start_node] + sequence
        question = f"Please choose the correct sequence of nodes based on the order they are visited using BFS. Visited the graph start node 0. You can choise A, B, C or D.\nA. {A_sequence} \nB. {bfs_sequence} \nC. {C_sequence} \nD. {D_sequence} \n"
        answer = f"B"
        return {"Q": question, "A": answer, "related_nodes": [start_node], "related_edges": None, "type": "Graph Traversal Graph"}

    def process_tree_structure_dataset(self, i):
        G = self.dataset[i]
        is_tree = nx.is_tree(G)
        question = "A binary tree is a tree data structure in which each node has at most two children, referred to as the left child and the right child. Based on the following description, determine if the given graph is a binary tree."
        answer = "Yes, it is a binary tree." if is_tree else "No, it is not a binary tree."
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "Tree Structure Graph"}

    def process_bipartite_graph_dataset(self, i):
        G = self.dataset[i]
        is_bipartite = nx.is_bipartite(G)
        question = " A bipartite graph is a special type of graph where the vertex set can be divided into two disjoint subsets such that every edge connects a vertex in one subset to a vertex in the other subset. Please determine if the given graph is bipartite."
        answer = "Yes, it is bipartite." if is_bipartite else "No, it is not bipartite."
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "Bipartite Graph"}

    def process_graph_coloring_dataset(self, i):
        G = self.dataset[i]
        coloring = nx.coloring.greedy_color(G, strategy="largest_first")
        num_colors = len(set(coloring.values()))
        question = "Use a greedy algorithm with the \"largest_first\" strategy to determine the minimum number of colors needed to color the graph, ensuring that no two adjacent nodes share the same color."
        answer = f"Minimum number of colors required: {num_colors}"
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "Graph Coloring"}

    def process_hamiltonian_dataset(self, i):
        G = self.dataset[i]
        try:
            cycle = self.hamiltonian_cycles[i]
            question = "A Hamiltonian cycle in this graph is a cycle that visits each node exactly once and returns to the starting node. If a Hamiltonian cycle exists in this graph, provide the sequence of nodes that form this cycle."
            answer = list(G.edges(data=True))
        except nx.NetworkXNoCycle:
            question = "A Hamiltonian cycle in this graph is a cycle that visits each node exactly once and returns to the starting node. If a Hamiltonian cycle exists in this graph, provide the sequence of nodes that form this cycle."
            answer = "No, it does not have a Hamiltonian cycle."
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "Hamiltonian Graph"}

    def process_tsp_dataset(self, i):
        G = self.dataset[i]
        # Since TSP is an NP-complete problem, it is solved here using the approximation algorithm
        path, length = tsp_nearest_neighbor(G)
        question = "The goal is to find the shortest possible route that visits each node exactly once and returns to the starting node.Please determine the optimal solution for this Traveling Salesman Problem (TSP).You can use Nearest Neighbor Algorithm solve this problem. Provide the sequence of nodes that form this shortest route and the total distance of this route.Start from node 0."
        answer = f"The TSP path is {length} and path is {path}."
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "TSP Graph"}

    def process_eulerian_dataset(self, i):
        G = self.dataset[i]
        has_eulerian_circuit = nx.is_eulerian(G)
        question = "An Eulerian circuit in this graph is a cycle that visits every edge exactly once and returns to the starting node.Please determine if an Eulerian circuit exists in this graph."
        answer = "Yes, it has an Eulerian circuit." if has_eulerian_circuit else "No, it does not have an Eulerian circuit."
        return {"Q": question, "A": answer, "related_nodes": None, "related_edges": None, "type": "Eulerian Graph"}
