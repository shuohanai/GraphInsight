from Query import Query


PromptsMap = {
    # Structure QA
    "node_number": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    # "average_degree": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Round the result to one decimal place. \nA: ',
    "is_connected": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    # "similarity": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Output the triplet of this graph in JSON format directly as: {{"triple": [[node_A, node_B, weight]]}} \nA: ',
    "exist_cycle": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "max_weight": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "max_n_degree_node": 'Q: {question}\nPlease provide the answer directly without the reasoning process. List the answers in the format of "[1, 2, ...]"".\nA: ',
    # Local QA
    "direct_connection": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "node_degree": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    # "sum_of_degrees": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "is_leaf_node": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "is_even_degree": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "neighbor_nodes": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "common_neighbors": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "degree_vs": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "edge_weight": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',

    # Special QA
    "Shortest Path Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Output it in JSON format as: {{"path":PATH,"distance":DISTANCE}} \nA: ',
    "Max Flow Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Output it in JSON format as: {{"path": PATH, "max_flow": MAX_FLOW}} \nA: ',
    "Graph Traversal Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "Tree Structure Graph": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
    "Bipartite Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "Graph Coloring": 'Q: {question}\nPlease provide the answer directly without the reasoning process. \nA: ',
    "Hamiltonian Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Output it in JSON format as: {{"Hamiltonian": YES OR NO, "Hamiltonian_path": PATH}} \nA: ',
    "TSP Graph": 'Q: {question}\nPlease provide the answer directly without the reasoning process. Output it in JSON format as: {{"length":LENGTH, "path": PATH}} \nA: ',
    "Eulerian Graph": 'Q: {question}\nPlease provide the answer of "Yes" or "No" directly without the reasoning process. \nA: ',
}

engineeringMAp = {
    'COT': 'Q: {question}\nLet\'s think step by step. \nA: ',
    'BAG': 'Q: {question}\nLet\'s construct a graph with the nodes and edges first. \nA: ',    
}

def generate_prompt(query: Query):
    if query.type not in PromptsMap:
        raise ValueError(f"Unsupported query type: {query.type}")
    base = PromptsMap[query.type]

    return base.format(question=query.question)

def generate_engineering_prompt(query: Query, prompt_engineering: str):
    if query.type not in PromptsMap:
        raise ValueError(f"Unsupported query type: {query.type}")
    base = engineeringMAp[prompt_engineering]    
    
    return base.format(question=query.question)


few_shot_map = {
        'node_number': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nA: There are 4 nodes.\nExample 2:\nGraph: (1, 2), (2, 3)\nA: There are 3 nodes.',
        
        'is_connected': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nA: Yes, the graph is connected.\nExample 2:\nGraph: (1, 2), (3, 4)\nA: No, the graph is not connected.',
        
        'exist_cycle': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 1)\nA: Yes, the graph contains a cycle.\nExample 2:\nGraph: (1, 2), (2, 3), (3, 4)\nA: No, the graph does not contain a cycle.',
        
        'max_weight': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2, 5), (2, 3, 10), (3, 4, 3)\nA: The maximum weight is 10.\nExample 2:\nGraph: (1, 2, 4), (2, 3, 6)\nA: The maximum weight is 6.',
        
        'max_n_degree_node': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4), (3, 4)\nA: The node with the highest degree is node 2 with degree 3.\nExample 2:\nGraph: (1, 2), (2, 3)\nA: The nodes with the highest degrees are node 1 and node 3 with degree 1.',
        
        'direct_connection': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3)\nU: 1, V: 2\nA: Yes, there is a direct connection.\nExample 2:\nGraph: (1, 2), (3, 4)\nU: 1, V: 3\nA: No, there is no direct connection.',
        
        'node_degree': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nN: 2\nA: The degree of node 2 is 3.\nExample 2:\nGraph: (1, 2), (3, 4)\nN: 1\nA: The degree of node 1 is 1.',
        
        'is_leaf_node': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3)\nN: 1\nA: Yes, node 1 is a leaf node.\nExample 2:\nGraph: (1, 2), (2, 3), (3, 4)\nN: 2\nA: No, node 2 is not a leaf node.',
        
        'is_even_degree': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nN: 2\nA: Yes, node 2 has an even degree.\nExample 2:\nGraph: (1, 2), (3, 4)\nN: 1\nA: No, node 1 does not have an even degree.',
        
        'neighbor_nodes': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nN: 2\nA: The neighbors of node 2 are nodes 1, 3, and 4.\nExample 2:\nGraph: (1, 2), (3, 4)\nN: 1\nA: The neighbor of node 1 is node 2.',
        
        'common_neighbors': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nU: 1, V: 3\nA: Yes, the common neighbor is node 2.\nExample 2:\nGraph: (1, 2), (3, 4)\nU: 1, V: 3\nA: No, there are no common neighbors.',
        
        'degree_vs': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nU: 2, V: 3\nA: Yes, the degree of node 2 is greater than the degree of node 3.\nExample 2:\nGraph: (1, 2), (3, 4)\nU: 1, V: 3\nA: No, the degree of node 1 is not greater than the degree of node 3.',
        
        'edge_weight': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2, 5), (2, 3, 10)\nU: 1, V: 2\nA: The weight of the edge between node 1 and node 2 is 5.\nExample 2:\nGraph: (1, 2, 4), (2, 3, 6)\nU: 2, V: 3\nA: The weight of the edge between node 2 and node 3 is 6.',
        
        'find_all_connected_edges': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nEdge: (2, 3)\nA: The edges connected to (2, 3) are (1, 2) and (3, 4).\nExample 2:\nGraph: (1, 2), (2, 3), (2, 4)\nEdge: (2, 4)\nA: The edges connected to (2, 4) are (1, 2) and (2, 3).',
        
        'is_complete_subgraph': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (1, 3)\nNodes: [1, 2, 3]\nA: Yes, these nodes form a complete subgraph.\nExample 2:\nGraph: (1, 2), (2, 3)\nNodes: [1, 2, 3]\nA: No, these nodes do not form a complete subgraph.',
        
        'find_highest_degree_neighbor_of_neighbors': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (2, 4)\nNode: 1\nA: The highest-degree neighbor\'s neighbor is node 2 with degree 3.\nExample 2:\nGraph: (1, 2), (2, 3)\nNode: 1\nA: The highest-degree neighbor\'s neighbor is node 2 with degree 2.',
        
        'find_third_order_neighbors': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nNode: 1\nA: The third-order neighbor is node 4.\nExample 2:\nGraph: (1, 2), (2, 3), (3, 4), (4, 5)\nNode: 1\nA: The third-order neighbors are nodes 4 and 5.',
        
        'find_direct_neighbors_of_specified_node': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nNode: 2, Specified Node: 3\nA: The neighbor of node 2 that is directly connected to node 3 is node 2.\nExample 2:\nGraph: (1, 2), (3, 4)\nNode: 1, Specified Node: 2\nA: The neighbor of node 1 that is directly connected to node 2 is node 1.',
        
        'find_connected_neighbor_pairs': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 4)\nNode: 2\nA: The connected pairs among the neighbors of node 2 are (1, 3).\nExample 2:\nGraph: (1, 2), (2, 3), (2, 4)\nNode: 2\nA: The connected pairs among the neighbors of node 2 are (1, 3), (1, 4), and (3, 4).',
        
        'find_triangles': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 1)\nNode: 1\nA: The triangle formed with node 1 is (1, 2, 3).\nExample 2:\nGraph: (1, 2), (2, 3), (3, 4)\nNode: 1\nA: There are no triangles formed with node 1.',
        
        'find_common_neighbors_of_edge_nodes': 'Q: {question}\nA:\n Example 1:\nGraph: (1, 2), (2, 3), (3, 1)\nEdge: (1, 2)\nA: The common neighbors of nodes 1 and 2 are node 3.\nExample 2:\nGraph: (1, 2), (3, 4)\nEdge: (1, 2)\nA: There are no common neighbors of nodes 1 and 2.'
    }


def generate_few_shot_prompting(query: Query):

    if query.type not in few_shot_map:
        raise ValueError(f"Unsupported query type: {query.type}")
    base = few_shot_map[query.type]

    return base.format(question=query.question)
    
    # return few_shot_map



def one_shot_prompt(graph_type):
    node_number = "This is a undirected graph with the following edges:\nFrom node 0 to node 1, distance is 3\nFrom node 0 to node 2, distance is 6\nFrom node 1 to node 7, distance is 10\nFrom node 1 to node 6, distance is 2\nFrom node 1 to node 4, distance is 1\nFrom node 2 to node 7, distance is 7\nFrom node 2 to node 6, distance is 3\nFrom node 3 to node 7, distance is 3\nFrom node 3 to node 4, distance is 10\nFrom node 4 to node 6, distance is 5\nFrom node 4 to node 5, distance is 9\nFrom node 6 to node 7, distance is 10Q: How many nodes in this graph? Please provide the answer directly without the reasoning process. \nA: 8\n"
    average_degree = "This is a undirected graph with the following edges:\nFrom node 0 to node 1, distance is 3\nFrom node 0 to node 2, distance is 6\nFrom node 1 to node 7, distance is 10\nFrom node 1 to node 6, distance is 2\nFrom node 1 to node 4, distance is 1\nFrom node 2 to node 7, distance is 7\nFrom node 2 to node 6, distance is 3\nFrom node 3 to node 7, distance is 3\nFrom node 3 to node 4, distance is 10\nFrom node 4 to node 6, distance is 5\nFrom node 4 to node 5, distance is 9\nFrom node 6 to node 7, distance is 10Q: What's the average degree of this graph? Round the result to one decimal place. Please provide the answer directly without the reasoning process. \nA: 3.0 \n"
    is_connected = "This is a undirected graph with the following edges:\nFrom node 0 to node 1, distance is 3\nFrom node 0 to node 2, distance is 6\nFrom node 1 to node 7, distance is 10\nFrom node 1 to node 6, distance is 2\nFrom node 1 to node 4, distance is 1\nFrom node 2 to node 7, distance is 7\nFrom node 2 to node 6, distance is 3\nFrom node 3 to node 7, distance is 3\nFrom node 3 to node 4, distance is 10\nFrom node 4 to node 6, distance is 5\nFrom node 4 to node 5, distance is 9\nFrom node 6 to node 7, distance is 10Q: Is this graph a connected graph? Please provide the answer directly without the reasoning process. \nA: Yes \n"
    similarity = "This is a undirected graph with the following edges:\nFrom node 0 to node 1, distance is 3\nFrom node 0 to node 2, distance is 6\nFrom node 1 to node 7, distance is 10\nFrom node 1 to node 6, distance is 2\nFrom node 1 to node 4, distance is 1\nFrom node 2 to node 7, distance is 7\nFrom node 2 to node 6, distance is 3\nFrom node 3 to node 7, distance is 3\nFrom node 3 to node 4, distance is 10\nFrom node 4 to node 6, distance is 5\nFrom node 4 to node 5, distance is 9\nFrom node 6 to node 7, distance is 10Q: Please output the triplet of this graph in JSON format.For example: \\{\"triple\"\\:[(node_A,node_B,weight)]}\n A:{\"triple\"\\:[[0, 1, 3], [0, 2, 6], [1, 7, 10], [1, 6, 2], [1, 4, 1], [2, 7, 7], [2, 6, 3], [3, 7, 3], [3, 4, 10], [4, 6, 5], [4, 5, 9], [6, 7, 10]]}\n"
    if graph_type == "shortest_path":
        special_prompt = "This is a undirected graph with the following edges:\nFrom node 0 to node 1, distance is 3\nFrom node 0 to node 2, distance is 6\nFrom node 1 to node 7, distance is 10\nFrom node 1 to node 6, distance is 2\nFrom node 1 to node 4, distance is 1\nFrom node 2 to node 7, distance is 7\nFrom node 2 to node 6, distance is 3\nFrom node 3 to node 7, distance is 3\nFrom node 3 to node 4, distance is 10\nFrom node 4 to node 6, distance is 5\nFrom node 4 to node 5, distance is 9\nFrom node 6 to node 7, distance is 10Q: What is the shortest path from node 4 to node 2? How long is it?Please provide the answer directly without the reasoning process and output it in JSON format. For example: \\{\"path\"\\:PATH,\"distance\":DISTANCE}  \nA: {\"path\"\\:[4, 1, 6, 2],\"distance\":6} \n"
    elif graph_type == "graph_traversal":
        special_prompt = "This is a undirected graph with the following edges:\nFrom node 0 to node 3, distance is 5\nFrom node 0 to node 5, distance is 1\nFrom node 0 to node 4, distance is 3\nFrom node 0 to node 7, distance is 4\nFrom node 1 to node 4, distance is 4\nFrom node 1 to node 5, distance is 1\nFrom node 2 to node 6, distance is 2\nFrom node 2 to node 3, distance is 8\nFrom node 2 to node 7, distance is 3\nFrom node 3 to node 6, distance is 2\nFrom node 3 to node 7, distance is 10\nFrom node 4 to node 5, distance is 6\nFrom node 5 to node 7, distance is 5Q: Implement the Breadth-First Search (BFS) algorithm to traverse the graph and return the list of edges traversed in the order they are visited.Visited the graph start node 0.Please provide the answer directly without the reasoning process and output it in LIST format. For example: [[1,2],[2,3],[3,4]]  \nA: The BFS traversal tree edges are [(0, 3), (0, 5), (0, 4), (0, 7), (3, 2), (3, 6), (5, 1)]. \n"
    elif graph_type == "tree_structure":
        special_prompt = "This is a undirected graph with the following edges:\nFrom node 0 to node 3, distance is 7\nFrom node 1 to node 5, distance is 6\nFrom node 2 to node 4, distance is 3\nFrom node 3 to node 5, distance is 4\nFrom node 3 to node 7, distance is 7\nFrom node 4 to node 7, distance is 7\nFrom node 5 to node 6, distance is 1Q: Is this a tree-structured graph data?Please provide the answer directly without the reasoning process .\nA: Yes, it is a tree. \n"
    elif graph_type == "bipartite_graph":
        special_prompt = "This is a undirected graph with the following edges:\nFrom node 0 to node 6, distance is 4\nFrom node 0 to node 7, distance is 6\nFrom node 1 to node 6, distance is 4\nFrom node 1 to node 7, distance is 6\nFrom node 2 to node 4, distance is 9\nFrom node 2 to node 5, distance is 3\nFrom node 2 to node 7, distance is 8\nFrom node 3 to node 6, distance is 3\nFrom node 3 to node 7, distance is 1Q: Is this graph bipartite?Please provide the answer directly without the reasoning process .\nA: Yes, it is bipartite. \n"
    return {
        "node_number": node_number,
        "average_degree": average_degree,
        "is_connected": is_connected,
        "similarity": similarity,
        "special_prompt": special_prompt
    }
