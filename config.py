from default_args import *
import os
############################################
# region Data config
# RESULT_PATH = os.path.join(
#     "results",
#     model_path.split('/')[-1],  input_format+ 
#     '/'
# )

RESULT_PATH = os.path.join(
    "results",
    model_path.split('/')[-2], input_format+ '_'+
    ("RAG_" if rag else "NORAG_") +
    ("REORDER_" if reorder else "NOREORDER_") +
    ("SEP" if reorder_sep else "NOSEP") + ("few_shot" if few_shot_prompting else "") +
    ('_' + baseline_strategy if baseline_strategy in ['bfs', 'dfs', 'shortest_path'] else "") +
    f"_{description_format}_{prompt_engineering}" +
    ("_smooth" if use_adjusted_threshold else "") +
    '/'
)
DATA_PATH = "Graphs/"
# endregion
    # str(top_rate) +  # 确保 top_rate 是字符串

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
importance_threshold = 0.134

# importance_threshold = 0.05

# endregion

print(RESULT_PATH)