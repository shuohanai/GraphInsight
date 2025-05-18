from enum import Enum, auto
from Query import Query
import networkx as nx


class Strategy(Enum):
    NODE = auto()
    DEGREE = auto()
    ADJACENCY = auto()
    NONE = auto()
    EDGE = auto()


RAG_strategy = {
    # Structure QA
    "node_number": Strategy.NONE,
    # "average_degree": Strategy.DEGREE,
    "is_connected": Strategy.NONE,
    # "similarity": Strategy.NONE,
    "exist_cycle": Strategy.NONE,
    "max_weight": Strategy.NONE,
    "max_n_degree_node": Strategy.NONE,

    # Local QA
    "direct_connection": Strategy.ADJACENCY,
    "node_degree": Strategy.DEGREE,
    # "sum_of_degrees": Strategy.DEGREE,
    "common_neighbors": Strategy.ADJACENCY,
    "is_leaf_node": Strategy.DEGREE,
    "is_even_degree": Strategy.DEGREE,
    "neighbor_nodes": Strategy.ADJACENCY,
    "degree_vs": Strategy.DEGREE,
    "edge_weight": Strategy.EDGE,

    # Special QA
    "Shortest Path Graph": Strategy.NONE,
    "Max Flow Graph": Strategy.NONE,
    "Graph Traversal Graph": Strategy.NONE,
    "Tree Structure Graph": Strategy.NONE,
    "Bipartite Graph": Strategy.NONE,
    "Graph Coloring": Strategy.NONE,
    "Hamiltonian Graph": Strategy.NONE,
    "TSP Graph": Strategy.NONE,
    "Eulerian Graph": Strategy.NONE,
}


class RAGPipeline:
    def __init__(self, query: Query, graph: nx.Graph):
        self.query = query
        self.G = graph

    def __str__(self):
        return self.process()

    def get_strategy(self):
        return RAG_strategy.get(self.query.type, Strategy.NONE)

    def process(self):
        strategy = RAG_strategy.get(self.query.type, Strategy.NONE)
        match strategy:
            case Strategy.NODE:
                return self.node_strategy()
            case Strategy.DEGREE:
                return self.degree_strategy()
            case Strategy.ADJACENCY:
                return self.adjacency_strategy()
            case Strategy.EDGE:
                return self.edge_strategy()
            case Strategy.NONE:
                return self.none_strategy()

    def node_strategy(self):
        return "Question-Related Node List:\n"+str(self.query.related_nodes)

    def edge_strategy(self):
        return "Question-Related Edge List(Tuple[src, dst, weight]):\n"+str(self.query.related_edges)

    def degree_strategy(self):
        degree_map = {
            node: self.G.degree(node) for node in self.G.nodes
        }
        return "Question-Related Degree Map:\n"+str(degree_map)

    def adjacency_strategy(self):
        adj_map = {
            node: list(self.G.neighbors(node)) for node in self.G.nodes
        }
        return "Question-Related Adjacency List:\n"+str(adj_map)

    def none_strategy(self):
        return ""
