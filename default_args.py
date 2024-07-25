
############################################
# region Args config
n = 2
best_of = 5
temperature = 0.05
top_p = 0.95
frequency_penalty = 0.1
max_tokens = 20000
model_path = '/raid/share_files/models/Mistral-7B-Instruct-v0.2'
# model_path = '/back-up/LLMs/qwen/Qwen2-7B-Instruct'
tensor_parallel_size = 1
trust_remote_code = True
gpu_memory_utilization = 0.45
enforce_eager = True
reorder_strategy = "importance"
mark_strategy = "pagerank"
emphasize = True
importance_prompt = True
separate_inference_list = False

# prompt_engineering = 'BAG'
prompt_engineering = 'No strategy'
description_format = 'Normal'
# description_format = 'Adjacency_matrices'

rag = False
reorder = True
reorder_sep = True

# endregion
