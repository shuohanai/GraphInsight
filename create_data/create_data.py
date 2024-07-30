import networkx as nx
import random
import json
import networkx as nx
import random
import json
from pathlib import Path
import matplotlib.pyplot as plt
import itertools
from GraphDatasetGenerator import GraphDatasetGenerator
from GraphDataProcessor import GraphDataProcessor


def main(graph_types, num_graphs, num_nodes):
    for i in num_nodes:
        generator = GraphDatasetGenerator(num_graphs, i)
        processors = []
        for graph_type, graph_name in graph_types:
            # print(graph_name)

            save_dir_file = SAVE_DIR + graph_name + "/"
            path = Path(save_dir_file)
            if not path.exists():
                path.mkdir(parents=True)
            save_name = save_dir_file + \
                "graph_{num_nodes}.json".format(num_nodes=i)
            if graph_type == "hamiltonian":
                dataset, hamiltonian_cycles = generator.generate(graph_type)
                processor = GraphDataProcessor(
                    dataset, hamiltonian_cycles, graph_name)
            else:
                dataset = generator.generate(graph_type)
                processor = GraphDataProcessor(dataset, [], graph_name)
            text_data = processor.graph_to_text()
            with open(save_name, 'w', encoding='utf-8') as file:
                json.dump(text_data, file, ensure_ascii=False, indent=1)
    print("generete end!")


# 示例使用
graph_types = [
    ("shortest_path", "Shortest Path Graph"),
    # ("max_flow", "Max Flow Graph"),
    # ("graph_traversal", "Graph Traversal Graph"),
    # ("tree_structure", "Tree Structure Graph"),
    # ("bipartite_graph", "Bipartite Graph"),
    # ("graph_coloring", "Graph Coloring"),
    # ("hamiltonian", "Hamiltonian Graph"),
    # ("tsp", "TSP Graph"),
    # ("eulerian", "Eulerian Graph")
]


SAVE_DIR = "../Graphs/"

num_graphs = 25

num_nodes = [i for i in range(15, 201, 15)]
# num_nodes = [i for i in range(100, 161, 15)]

main(graph_types, num_graphs, num_nodes)
