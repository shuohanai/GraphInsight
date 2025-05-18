import networkx as nx
import random
import json

class GraphDataProcessor:
    """Process graph data into structured format for evaluation."""
    
    def __init__(self, dataset, graph_name="Random Graph"):
        """Initialize the graph data processor.
        
        Args:
            dataset: List of graph objects
            graph_name: Name of graph type for labeling
        """
        self.dataset = dataset
        self.graph_name = graph_name

    def graph_to_text(self):
        """Convert graphs to text description format with Q&A data.
        
        Returns:
            List of dictionaries containing graph description and Q&A data
        """
        text_data = []
        for G in self.dataset:
            if not isinstance(G, nx.Graph):
                raise ValueError("Dataset must contain networkx graph objects")

            edges = list(G.edges(data=True))
            degrees = dict(G.degree())
            exist_cycle = len(nx.cycle_basis(G)) > 0 if not nx.is_directed(G) else False
            is_tree = nx.is_tree(G) if not nx.is_directed(G) else False
            is_connected = nx.is_connected(G) if not nx.is_directed(G) else nx.is_weakly_connected(G)
            components = [list(component) for component in nx.connected_components(G)] if not nx.is_directed(G) else [list(component) for component in nx.weakly_connected_components(G)]
            avg_degree = sum(dict(G.degree()).values()) / G.number_of_nodes()
            diameter = nx.diameter(G) if is_connected else 'undefined'

            graph_type = "directed" if nx.is_directed(G) else "undirected"
            edge_descriptions = [
                f"From node {u} to node {v}, distance is {data['weight']}" for u, v, data in edges]
            graph_description = f"This is an {graph_type} graph with the following edges:\n" + "\n".join(
                edge_descriptions)
            
            # Create randomized version of description
            random_edges = edge_descriptions.copy()
            random.shuffle(random_edges)
            random_graph_description = f"This is an {graph_type} graph with the following edges:\n" + "\n".join(
                random_edges)

            # Basic structure questions
            structure_qa = self._generate_structure_qa(G, edges, degrees, exist_cycle, is_connected)
            
            # Local questions about specific nodes/edges
            local_qa = self._generate_local_qa(G, list(G.nodes))

            text_graph = {
                "nodes": list(G.nodes),
                "edges": [{"source": u, "target": v, "weight": data['weight']} for u, v, data in edges],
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
                "graph_description": graph_description,
                "random_graph_description": random_graph_description,
                "QA": {
                    "structure_qa": structure_qa,
                    "local_qa": local_qa
                }
            }
            text_data.append(text_graph)
        return text_data

    def _generate_structure_qa(self, G, edges, degrees, exist_cycle, is_connected):
        """Generate questions about the graph structure."""
        max_weight = max(data["weight"] for _, _, data in edges) if edges else 0
        top_nodes = sorted([(node, degree) for node, degree in degrees.items()], 
                         key=lambda x: x[1], reverse=True)[:3]
        
        return {
            "node_number": {
                "Q": "How many nodes are in this graph?",
                "A": G.number_of_nodes(),
                "related_nodes": list(G.nodes),
                "type": "node_number"
            },
            "is_connected": {
                "Q": "Is this graph a connected graph?",
                "A": "Yes" if is_connected else "No",
                "type": "is_connected"
            },
            "exist_cycle": {
                "Q": "Does this graph contain a cycle?",
                "A": "Yes" if exist_cycle else "No",
                "type": "exist_cycle"
            },
            "max_weight": {
                "Q": "What is the maximum weight of the edges in this graph?",
                "A": max_weight,
                "type": "max_weight"
            },
            "max_degree_nodes": {
                "Q": f"What are the nodes with the 3 highest degrees in this graph?",
                "A": top_nodes,
                "related_nodes": [node for node, _ in top_nodes],
                "type": "max_degree_nodes"
            }
        }

    def _generate_local_qa(self, G, nodes):
        """Generate questions about local properties of the graph."""
        qa = {}
        
        # Direct connection
        if len(nodes) >= 2:
            u, v = random.sample(nodes, 2)
            has_connection = G.has_edge(u, v)
            qa["direct_connection"] = {
                "Q": f"Is there a direct connection between node {u} and node {v}?",
                "A": "Yes" if has_connection else "No",
                "related_nodes": [u, v],
                "type": "direct_connection"
            }
        
        # Node degree
        if nodes:
            node = random.choice(nodes)
            qa["node_degree"] = {
                "Q": f"What is the degree of node {node}?",
                "A": G.degree(node),
                "related_nodes": [node],
                "type": "node_degree"
            }
        
        # Neighbor nodes
        if nodes:
            node = random.choice(nodes)
            neighbors = list(G.neighbors(node))
            qa["neighbor_nodes"] = {
                "Q": f"Who are the neighbors of node {node}?",
                "A": neighbors,
                "related_nodes": [node],
                "type": "neighbor_nodes"
            }
        
        # Edge weight
        edges = list(G.edges(data=True))
        if edges:
            edge = random.choice(edges)
            u, v, data = edge
            qa["edge_weight"] = {
                "Q": f"What is the weight of the edge between node {u} and node {v}?",
                "A": data["weight"],
                "related_nodes": [u, v],
                "type": "edge_weight"
            }
            
        return qa