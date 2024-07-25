from default_args import *
import os
############################################
# region Data config
RESULT_PATH = os.path.join(
    "results",
    model_path.split('/')[-2],
    ("RAG_" if rag else "NORAG_") +
    ("REORDER_" if reorder else "NOREORDER_") +
    ("SEP" if reorder_sep else "NOSEP") +
    f"_{description_format}_{prompt_engineering}"
)
DATA_PATH = "Graphs/"
# endregion

############################################
# region Task config
graph_types = [
    ("shortest_path", "Shortest Path Graph"),
    # ("max_flow", "Max Flow Graph"),
    # ("graph_traversal", "Graph Traversal Graph"),
    #("tree_structure", "Tree Structure Graph"),
    # ("bipartite_graph", "Bipartite Graph"),
    # ("graph_coloring", "Graph Coloring"),
    # ("hamiltonian", "Hamiltonian Graph"),
    # ("tsp", "TSP Graph"),
    # ("eulerian", "Eulerian Graph")
]
structure_types = ["node_number",
                   "average_degree", "is_connected", "similarity"]
special_types = ["max_flow", "graph_coloring",
                 "hamiltonian", "tsp", "eulerian"]
# endregion


############################################
# region ReOrder config
reverse_order = False
importance_threshold = 0.05
importance_prompt = False
# endregion
