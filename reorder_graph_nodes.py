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

def generate_edges_bfs(G):
    edges = []
    visited = set()
    queue = [0]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.add(node)
            for neighbor in sorted(G.neighbors(node)):
                if neighbor not in visited:
                    edges.append((node, neighbor, G[node][neighbor]))
                    queue.append(neighbor)
    return edges

def generate_edges_dfs(G):
    edges = []
    visited = set()
    stack = [0]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for neighbor in sorted(G.neighbors(node), reverse=True):
                if neighbor not in visited:
                    edges.append((node, neighbor, G[node][neighbor]))
                    stack.append(neighbor)
    return edges

def generate_edges_shortest_path(G):
    edges = []
    added_edges = set()
    for target in G.nodes():
        if target != 0:
            try:
                path = nx.shortest_path(G, source=0, target=target)
                for i in range(len(path) - 1):
                    edge = (path[i], path[i + 1], G[path[i]][path[i + 1]])
                    if (path[i], path[i + 1]) not in added_edges and (path[i + 1], path[i]) not in added_edges:
                        edges.append(edge)
                        added_edges.add((path[i], path[i + 1]))
                        added_edges.add((path[i + 1], path[i]))
            except nx.NetworkXNoPath:
                print(f"No path between 0 and {target}. Skipping this node.")
                continue
    # Ensure all edges are included
    for u, v, data in G.edges(data=True):
        if (u, v) not in added_edges and (v, u) not in added_edges:
            edges.append((u, v, data))
            added_edges.add((u, v))
            added_edges.add((v, u))
    return edges

def generate_edges_random_walk(G):
    edges = []
    visited = set()
    current_node = 0
    while len(visited) < len(G.nodes):
        visited.add(current_node)
        neighbors = list(G.neighbors(current_node))
        if neighbors:
            next_node = np.random.choice(neighbors)
            edges.append((current_node, next_node, G[current_node][next_node]))
            current_node = next_node
        else:
            break
    return edges

def reorder_baseline(graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, importance_prompt=True, emphasize=False, baseline_strategy='bfs'):
    G = construct_graph(graph_description)
    G = mark_elements(G, mark_strategy)

    ordered_nodes = reorder_elements(G, reverse_order)

    new_graph_description = "This is an undirected graph with the following edges:\n"

    if baseline_strategy == 'bfs':
        edges = generate_edges_bfs(G)
    elif baseline_strategy == 'dfs':
        edges = generate_edges_dfs(G)
    elif baseline_strategy == 'shortest_path':
        edges = generate_edges_shortest_path(G)
    elif baseline_strategy == 'random_walk':
        edges = generate_edges_random_walk(G)
    else:
        raise ValueError("Unsupported generation strategy")

    added_edges = set()
    
    for edge in edges:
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

    # Print importance scores
    print("Node importance scores:")
    for node, data in G.nodes(data=True):
       print(f"Node {node}: {data['importance']}")

    print("\nEdge importance scores:")
    for u, v, data in G.edges(data=True):
       print(f"Edge ({u}, {v}): {data['importance']}")

    return new_graph_description

def reorder_graph_nodes(graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, importance_prompt=True, emphasize=False):
    G = construct_graph(graph_description)
    # Mark elements
    G = mark_elements(G, mark_strategy)

    ordered_nodes = reorder_elements(G, reverse_order)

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

        node_threshold_index = int(
            len(important_nodes_sorted) * importance_threshold)
        edge_threshold_index = int(
            len(important_edges_sorted) * importance_threshold)

        important_nodes_str = ", ".join(
            str(node) for node, _ in important_nodes_sorted[:node_threshold_index])
        important_edges_str = ", ".join(
            f"({edge[0]}, {edge[1]})" for edge in important_edges_sorted[:edge_threshold_index])

        if emphasize:
            new_graph_description += f"\nNodes {important_nodes_str} are relatively important for the structure of the graph.\n"
        # new_graph_description += f"\nEdges {important_edges_str} are relatively important for the structure of the graph.\n"


    return new_graph_description

def main():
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

    # Test BFS
    print("BFS order:")
    new_graph_description = reorder_baseline(
        graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, baseline_strategy='bfs')
    print(new_graph_description)

    # Test DFS
    print("\nDFS order:")
    new_graph_description = reorder_baseline(
        graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, baseline_strategy='dfs')
    print(new_graph_description)

    # Test Shortest Path
    print("\nShortest Path order:")
    new_graph_description = reorder_baseline(
        graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, baseline_strategy='shortest_path')
    print(new_graph_description)

    # Test Random Walk
    print("\nRandom Walk order:")
    new_graph_description = reorder_baseline(
        graph_description, reverse_order=False, mark_strategy='pagerank', importance_threshold=0.05, baseline_strategy='random_walk')
    print(new_graph_description)

if __name__ == "__main__":
    main()