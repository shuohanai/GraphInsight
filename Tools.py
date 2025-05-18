import networkx as nx
import unittest
import matplotlib as plt
import numpy as np
Structure_QA = {
    "node_number",
    "average_degree",
    "is_connected",
    "similarity",
}

Local_QA = {
    "direct_connection",
    "node_degree",
    "sum_of_degrees",
    "common_neighbors",
    "is_leaf_node",
    "is_even_degree",
    "neighbor_nodes",
}
Special_QA: {
    "Shortest Path Graph",
    "Max Flow Graph",
    "Graph Traversal Graph",
    "Tree Structure Graph",
    "Bipartite Graph",
    "Graph Coloring",
    "Hamiltonian Graph",
    "TSP Graph",
    "Eulerian Graph",
}


def construct_graph(graph_description) -> nx.Graph:

    edges = []
    lines = graph_description.strip().split('\n')[1:]  # Skip the first line

    for line in lines:
        parts = line.split()
        from_node = int(parts[2])
        to_node = int(parts[5].rstrip(','))
        distance = int(parts[8])
        edges.append((from_node, to_node, distance))

    G = nx.Graph()
    for edge in edges:
        G.add_edge(edge[0], edge[1], weight=edge[2])

    # Check if the graph is empty
    if len(G.nodes) == 0:
        raise ValueError(
            "Parsed graph is empty. Please check the graph description format.")
    return G


def get_edge_list(graph_description):
    edges = []
    lines = graph_description.strip().split('\n')[1:]  # Skip the first line

    for line in lines:
        parts = line.split()
        from_node = int(parts[2])
        to_node = int(parts[5].rstrip(','))
        distance = int(parts[8])
        edges.append((from_node, to_node, distance))
    return edges


def get_Adjacency_format(graph_description, description_format):
    """
    Converts a graph description into the specified adjacency format.

    Parameters:
    graph_description (str): The description of the graph.
    description_format (str): The desired format of the adjacency representation.
                              Options are 'Adjacency_matrix' or 'Adjacency_list'.

    Returns:
    str: A string representation of the graph in the specified format.
    """
    G = construct_graph(graph_description)

    format_functions = {
        'Adjacency_matrix': lambda G: nx.to_numpy_array(G, dtype=float),
        'Adjacency_list': lambda G: list(G.edges(data=True))  # 包含边的权重
    }

    format_function = format_functions.get(description_format)
    if format_function is None:
        raise ValueError(
            f"Unsupported description format: {description_format}")

    formatted_output = format_function(G)

    if description_format == 'Adjacency_matrix':
        # Convert numpy array to list for better readability
        formatted_output = formatted_output.tolist()
        formatted_output = "\n".join(
            [" ".join(map(str, row)) for row in formatted_output])
    elif description_format == 'Adjacency_list':
        edge_list = get_edge_list(graph_description)
        adj_list = {}

        for edge in edge_list:
            if edge[0] not in adj_list:
                adj_list[edge[0]] = []
            adj_list[edge[0]].append((edge[1], edge[2]))

        format_adj_list = []
        for key, value in adj_list.items():
            format_adj_list.append({
                "source node": key,
                "Adjacent List": [
                    {"destination node": edge[0], "distance": edge[1]} for edge in value
                ]
            })
        formatted_output = str(format_adj_list)

    return f"This is an undirected graph:\n{formatted_output}"


def plot_adjusted_threshold_curve(importance_threshold, gamma, lambda_, kappa):
    node_counts = range(10, 201, 10)  
    adjusted_thresholds = []

    for N in node_counts:
        adjusted_threshold = importance_threshold / \
            (1 + gamma * (N - 1) + lambda_ * np.exp(-kappa * N))
        adjusted_thresholds.append(adjusted_threshold)

    plt.figure(figsize=(10, 6))
    plt.plot(node_counts, adjusted_thresholds, marker='o')
    plt.title("Adjusted Importance Threshold vs. Number of Nodes")
    plt.xlabel("Number of Nodes")
    plt.ylabel("Adjusted Importance Threshold")
    plt.grid(True)

    plt.savefig("adjusted_threshold_curve.pdf")

    plt.show()
# plot_adjusted_threshold_curve(importance_threshold=0.134, gamma=0.01, lambda_=0.04, kappa=0.03)
