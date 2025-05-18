import networkx as nx
import numpy as np
from config import use_adjusted_threshold, top_rate

def construct_graph(graph_description):
    G = nx.Graph()
    lines = graph_description.split("\n")[1:]  # Skip the first line
    for line in lines:
        if line.startswith("From node"):
            parts = line.split()
            from_node = int(parts[2])
            to_node = int(parts[5].strip(","))
            distance = int(parts[8])
            G.add_edge(from_node, to_node, weight=distance)
    return G

def mark_elements(G, mark_strategy):
    if mark_strategy == 'degree':
        edge_centrality = nx.edge_betweenness_centrality(G)
    elif mark_strategy == 'edge_betweenness':
        edge_centrality = nx.edge_betweenness_centrality(G)
    elif mark_strategy == 'pagerank':
        edge_centrality = nx.edge_betweenness_centrality(G)
    else:
        raise ValueError("Unsupported mark strategy")
    for edge in G.edges:
        G.edges[edge]['importance'] = edge_centrality[edge]
    return G

def reorder_elements(G, importance_threshold, top_rate=top_rate):
    """
    Reorders the elements of the graph based on their importance and splits them according to the top_rate.

    Parameters:
    G (networkx.Graph): The input graph.
    importance_threshold (float): The threshold to determine important edges.
    top_rate (float): The rate to split the important edges. For example, top_rate=0.3 means 30% in the first part and 70% in the second part.

    Returns:
    tuple: A tuple containing three lists: first_half_important_edges, non_important_edges, second_half_important_edges.
    """
    edges_sorted = sorted(G.edges(data=True), key=lambda x: x[2]['importance'], reverse=True)
    edge_threshold_index = int(len(edges_sorted) * importance_threshold)
    important_edges = edges_sorted[:edge_threshold_index]
    non_important_edges = edges_sorted[edge_threshold_index:]
    
    split_index = int(len(important_edges) * top_rate)
    first_half_important_edges = important_edges[:split_index]
    second_half_important_edges = important_edges[split_index:]
    
    return first_half_important_edges, non_important_edges, second_half_important_edges

def calculate_adjusted_importance_threshold(importance_threshold, N, gamma=0.01, lambda_=0.04, kappa=0.03):
    return importance_threshold / (1 + gamma * (N - 1) + lambda_ * np.exp(-kappa * N))

def reorder_graph_edges(graph_description, mark_strategy='pagerank', importance_threshold=0.134, importance_prompt=True, top_rate=top_rate):
    G = construct_graph(graph_description)
    G = mark_elements(G, mark_strategy)

    first_half_important_edges, non_important_edges, second_half_important_edges = reorder_elements(G, importance_threshold, top_rate=top_rate)

    def format_edge(from_node, to_node, distance):
        if G.degree[from_node] > G.degree[to_node]:
            return f"From node {from_node} to node {to_node}, distance is {distance}\n"
        else:
            return f"From node {to_node} to node {from_node}, distance is {distance}\n"

    new_graph_description = "This is an undirected graph with the following edges:\n"
    
    for from_node, to_node, data in first_half_important_edges:
        new_graph_description += format_edge(from_node, to_node, data['weight'])
    for from_node, to_node, data in non_important_edges:
        new_graph_description += format_edge(from_node, to_node, data['weight'])
    for from_node, to_node, data in reversed(second_half_important_edges):
        new_graph_description += format_edge(from_node, to_node, data['weight'])

    if importance_prompt:
        N = len(G.edges())
        adjusted_importance_threshold = calculate_adjusted_importance_threshold(importance_threshold, N)
        

        threshold = adjusted_importance_threshold if use_adjusted_threshold else importance_threshold
        
        if N * threshold < 1:
            pass
        else:
            important_edges_sorted = sorted(G.edges(data=True), key=lambda x: x[2]['importance'], reverse=True)
            edge_threshold_index = int(len(important_edges_sorted) * threshold)
            important_edges_str = ", ".join(f"({edge[0]}, {edge[1]})" for edge in important_edges_sorted[:edge_threshold_index])
            new_graph_description += f"\nEdges {important_edges_str} are relatively important for the structure of the graph.\n"

    print("------------importance_threshold----------", importance_threshold)
    
    # # Print importance scores
    # print("\nEdge importance scores:")
    # for u, v, data in G.edges(data=True):
    #     print(f"Edge ({u}, {v}): {data['importance']}")

    return new_graph_description

def main():
    # Test cases
    graph_description = (
        "This is an undirected graph with the following edges:\n"
        "From node 0 to node 1, distance is 3\n"
        "From node 0 to node 2, distance is 6\n"
        "From node 1 to node 7, distance is 10\n"
        "From node 1 to node 6, distance is 2\n"
        "From node 1 to node 4, distance is 1\n"
        "From node 2 to node 7, distance is 7\n"
        "From node 2 to node 6, distance is 3\n"
        "From node 3 to node 7, distance is 3\n"
        "From node 3 to node 4, distance is 10\n"
        "From node 4 to node 6, distance is 5\n"
        "From node 4 to node 5, distance is 9\n"
        "From node 6 to node 7, distance is 10\n"
    )

    # Test without reversing the order
    print("Normal order:")
    new_graph_description = reorder_graph_edges(graph_description, mark_strategy='edge_betweenness', importance_threshold=0.5, importance_prompt=False, top_rate=0.5)
    print(new_graph_description)

if __name__ == "__main__":
    main()