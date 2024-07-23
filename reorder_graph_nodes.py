from Tools import construct_graph
import networkx as nx
import numpy as np


def mark_elements(G, mark_strategy):
    if mark_strategy == 'degree':
        node_centrality = nx.degree_centrality(G)
        edge_centrality = nx.edge_betweenness_centrality(G)
    elif mark_strategy == 'betweenness':
        node_centrality = nx.betweenness_centrality(G)
        edge_centrality = nx.edge_betweenness_centrality(G)
    elif mark_strategy == 'pagerank':
        node_centrality = nx.pagerank(G)
        edge_centrality = nx.edge_betweenness_centrality(G)
    else:
        raise ValueError("Unsupported mark strategy")
    for node in G.nodes:
        G.nodes[node]['importance'] = node_centrality[node]
    for edge in G.edges:
        G.edges[edge]['importance'] = edge_centrality[edge]
    return G


def reorder_elements(G, reverse_order):
    nodes_sorted = sorted(
        G.nodes(data=True), key=lambda x: x[1]['importance'], reverse=not reverse_order)
    return nodes_sorted


def reorder_graph_nodes(graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, importance_prompt=True, emphasize=False):
    G = construct_graph(graph_description)
    # Mark elements
    G = mark_elements(G, mark_strategy)

    # Reorder elements
    ordered_nodes = reorder_elements(G, reverse_order)

    # Generate new graph description
    new_graph_description = "This is an undirected graph with the following edges:\n"

    added_edges = set()
    for node, _ in ordered_nodes:
        edges_sorted = sorted(G.edges(
            node, data=True), key=lambda x: x[2]['importance'], reverse=not reverse_order)
        for edge in edges_sorted:
            from_node, to_node, data = edge
            distance = data['weight']
            if (from_node, to_node) not in added_edges and (to_node, from_node) not in added_edges:
                new_graph_description += f"From node {from_node} to node {to_node}, distance is {distance}\n"
                added_edges.add((from_node, to_node))
                added_edges.add((to_node, from_node))
    if importance_prompt:
        # Sort nodes and edges by importance in the normal order for the final statements
        important_nodes_sorted = sorted(
            G.nodes(data=True), key=lambda x: x[1]['importance'], reverse=True)
        important_edges_sorted = sorted(
            G.edges(data=True), key=lambda x: x[2]['importance'], reverse=True)

        # Calculate the threshold index for nodes and edges
        node_threshold_index = int(
            len(important_nodes_sorted) * importance_threshold)
        edge_threshold_index = int(
            len(important_edges_sorted) * importance_threshold)

        # Select the top nodes and edges based on the threshold
        important_nodes_str = ", ".join(
            str(node) for node, _ in important_nodes_sorted[:node_threshold_index])
        important_edges_str = ", ".join(
            f"({edge[0]}, {edge[1]})" for edge in important_edges_sorted[:edge_threshold_index])

        if emphasize:
            new_graph_description += f"\nNodes {important_nodes_str} are relatively important for the structure of the graph.\n"
        # new_graph_description += f"\nEdges {important_edges_str} are relatively important for the structure of the graph.\n"

    # Print importance scores
    # print("Node importance scores:")
    # for node, data in G.nodes(data=True):
    #    print(f"Node {node}: {data['importance']}")

    # print("\nEdge importance scores:")
    # for u, v, data in G.edges(data=True):
    #    print(f"Edge ({u}, {v}): {data['importance']}")

    return new_graph_description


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
new_graph_description = reorder_graph_nodes(
    graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05)
print(new_graph_description)

# Test with reversing the order
print("\nReversed order:")
new_graph_description = reorder_graph_nodes(
    graph_description, reverse_order=True, mark_strategy='pagerank', importance_threshold=0.05)
print(new_graph_description)
