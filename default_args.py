
############################################
# region Args config
n = 2
best_of = 5
temperature = 0.05
top_p = 0.95
frequency_penalty = 0.1
max_tokens = 20000
# # model_path = '/raid/share_files/models/Mistral-7B-Instruct-v0.2'
# model_path = '/back-up/LLMs/qwen/Qwen2-7B-Instruct'
# # model_path = '/back-up/LLMs/llama3/Meta-Llama-3.1-70B-Instruct'
# model_path = '/back-up/LLMs/llama3/Meta-Llama-3.1-70B-Instruct'
# # model_path = '/back-up/LLMs/qwen/Qwen2-7B-Instruct'
            
# model_path = '/raid/share_files/models/Llama-3-8B-Instruct-262k'
model_path = '/back-up/LLMs/llama3/Meta-Llama-3.1-8B-Instruct'

input_format= "Text description"

tensor_parallel_size = 1
trust_remote_code = True
gpu_memory_utilization = 0.44
enforce_eager = True
reorder_strategy = "importance"
mark_strategy = "pagerank"
emphasize = True
############################################
importance_prompt = True
separate_inference_list = False

# prompt_engineering = 'BAG'
prompt_engineering = 'No strategy'
description_format = 'Normal'
# description_format = 'Adjacency_matrix'
# ['Adjacency_matrix', 'Adjacency_list']
rag = False
reorder =  True
reorder_sep =  False

# endregion
gamma, lambda_, kappa = 0.01, 0.04, 0.03

baseline_strategy= 'shortest_path'
# baseline_strategy= 'no'
few_shot_prompting = False

top_rate = 0.3
use_adjusted_threshold =  True




# Input Formats 对应的配置字典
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
    "Text description+Shorstest": {
        "prompt_engineering": "No strategy",
        "description_format": "Normal",
        "rag": False,
        "reorder": False,
        "reorder_sep": False,
        "baseline_strategy": "shortest_path",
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




params = {
    "prompt_engineering": prompt_engineering,
    "description_format": description_format,
    "rag": rag,
    "reorder": reorder,
    "reorder_sep": reorder_sep,
    "baseline_strategy": baseline_strategy,
    "few_shot_prompting": few_shot_prompting
}

def update_params(input_format, params, input_formats_dict):
    if input_format in input_formats_dict:
        config = input_formats_dict[input_format]
        params.update(config)  # 更新参数字典
    return params

# 假设我们需要根据 'Text description' 格式更新参数
updated_params = update_params(input_format, params, input_formats_dict)

# 将更新后的参数值重新赋值给原本的变量
prompt_engineering = updated_params["prompt_engineering"]
description_format = updated_params["description_format"]
rag = updated_params["rag"]
reorder = updated_params["reorder"]
reorder_sep = updated_params["reorder_sep"]
baseline_strategy = updated_params["baseline_strategy"]
few_shot_prompting = updated_params["few_shot_prompting"]

# 输出更新后的变量值进行验证

print(f"input_format: {input_format}")
print(f"prompt_engineering: {prompt_engineering}")
print(f"description_format: {description_format}")
print(f"rag: {rag}")
print(f"reorder: {reorder}")
print(f"reorder_sep: {reorder_sep}")
print(f"baseline_strategy: {baseline_strategy}")
print(f"few_shot_prompting: {few_shot_prompting}")