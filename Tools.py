import networkx as nx
import unittest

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



import networkx as nx

def get_Adjacency_format(graph_description, description_format):
    """
    Converts a graph description into the specified adjacency format.

    Parameters:
    graph_description (str): The description of the graph.
    description_format (str): The desired format of the adjacency representation.
                              Options are 'Adjacency_matrices' or 'Adjacency_list'.

    Returns:
    str: A string representation of the graph in the specified format.
    """
    G = construct_graph(graph_description)
    
    format_functions = {
        'Adjacency_matrices': lambda G: nx.to_numpy_array(G, dtype=float),
        'Adjacency_list': lambda G: list(G.edges(data=True))  # 包含边的权重
    }
    
    format_function = format_functions.get(description_format)
    if format_function is None:
        raise ValueError(f"Unsupported description format: {description_format}")
    
    formatted_output = format_function(G)
    
    if description_format == 'Adjacency_matrices':
        formatted_output = formatted_output.tolist()  # Convert numpy array to list for better readability
        formatted_output = "\n".join([" ".join(map(str, row)) for row in formatted_output])
    elif description_format == 'Adjacency_list':
        formatted_output = "\n".join([f"{edge[0]} {edge[1]} {edge[2].get('weight', 1.0)}" for edge in formatted_output])
    
    return f"This is an undirected graph:\n{formatted_output}"
