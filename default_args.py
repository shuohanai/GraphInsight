
############################################
# region Args config
import os


n = 2
best_of = 5
temperature = 0.05
top_p = 0.95
frequency_penalty = 0.1
max_tokens = 4096

os.environ['CUDA_VISIBLE_DEVICES'] = '2'
model_path = '/back-up/LLMs/llama3/Meta-Llama-3-8B-Instruct'

input_format ="rag+ Position Optimization"

tensor_parallel_size = 1
trust_remote_code = True
gpu_memory_utilization = 0.44
enforce_eager = True
reorder_strategy = "importance"
mark_strategy = "edge_betweenness"
# mark_strategy = "node_betweenness"

emphasize = True  # no use

importance_prompt = True
separate_inference_list = False

gamma, lambda_, kappa = 0.08, 0.04, 0.03
top_rate = 0.65
use_adjusted_threshold = True

importance_threshold = 0.45
# use_adjusted_threshold = False
# Input Formats 
input_formats_dict = {
    "Text description": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "Text description+COT": {
        "prompt_engineering": "COT",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "Text description+Few-shot": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": True
    },
    "Text description+BFS": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "bfs",
        "few_shot_prompting": False
    },
    "Text description+DFS": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "dfs",
        "few_shot_prompting": False
    },
    "Text description+Shortest": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "shortest_path",
        "few_shot_prompting": False
    },
    "Random Walk": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "random_walk",
        "few_shot_prompting": False
    },    
    "Text description+BAG": {
        "prompt_engineering": "BAG",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "Adjacency list": {
        "prompt_engineering": "No strategy",
        "description_format": "Adjacency_list",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "Adjacency matrix": {
        "prompt_engineering": "No strategy",
        "description_format": "Adjacency_matrix",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "Position Optimization": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": True,
        "reorder_sep": True,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "rag": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": True,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    },
    "rag+ Position Optimization": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": True,
        "reorder": True,
        "reorder_sep": True,
        "baseline_strategy": "no",
        "few_shot_prompting": False
    }
}

def update_params(input_format, input_formats_dict):
    if input_format in input_formats_dict:
        return input_formats_dict[input_format]
    else:
        raise ValueError(f"Invalid input_format: {input_format}")


try:
    params = update_params(input_format, input_formats_dict)
except ValueError as e:
    print(e)
    params = {}  


prompt_engineering = params.get("prompt_engineering", "No strategy")
description_format = params.get("description_format", "Normal")
rag = params.get("rag", False)
reorder = params.get("reorder", False)
reorder_sep = params.get("reorder_sep", False)
baseline_strategy = params.get("baseline_strategy", "no")
few_shot_prompting = params.get("few_shot_prompting", False)


print(f"input_format: {input_format}")
print(f"prompt_engineering: {prompt_engineering}")
print(f"description_format: {description_format}")
print(f"rag: {rag}")
print(f"reorder: {reorder}")
print(f"reorder_sep: {reorder_sep}")
print(f"baseline_strategy: {baseline_strategy}")
print(f"few_shot_prompting: {few_shot_prompting}")
