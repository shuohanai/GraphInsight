import networkx as nx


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
    # 创建无向图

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
