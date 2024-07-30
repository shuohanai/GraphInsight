
############################################
# region Args config
n = 2
best_of = 5
temperature = 0.05
top_p = 0.95
frequency_penalty = 0.1
max_tokens = 20000
model_path = '/raid/share_files/models/Llama-3-8B-Instruct-262k'
# model_path = '/back-up/LLMs/qwen/Qwen2-7B-Instruct'
tensor_parallel_size = 2
trust_remote_code = True
gpu_memory_utilization = 0.72
enforce_eager = True
reorder_strategy = "importance"
mark_strategy = "pagerank"
emphasize = True
############################################
importance_prompt = True
separate_inference_list = False

# prompt_engineering = 'COT'
prompt_engineering = 'No strategy'
description_format = 'Normal'
# description_format = 'Adjacency_matrices'

rag = True
reorder =  False
reorder_sep =  False

# endregion
gamma, lambda_, kappa = 0.01, 0.04, 0.03