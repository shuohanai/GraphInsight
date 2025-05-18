import default_args
import argparse


def get_args():
    parser = argparse.ArgumentParser(
        description='Process graph types and LLM parameters.')
    parser.add_argument('--n', type=int, default=default_args.n,
                        help='Number of samples to generate.')
    parser.add_argument('--best_of', type=int, default=default_args.best_of,
                        help='Number of candidates to consider for best sample.')
    parser.add_argument('--temperature', type=float,
                        default=default_args.temperature, help='Sampling temperature.')
    parser.add_argument('--top_p', type=float, default=default_args.top_p,
                        help='Nucleus sampling parameter.')
    parser.add_argument('--frequency_penalty', type=float,
                        default=default_args.frequency_penalty, help='Frequency penalty.')
    parser.add_argument('--max_tokens', type=int,
                        default=default_args.max_tokens, help='Maximum number of tokens.')
    
    parser.add_argument('--model_path', type=str,
                        default=default_args.model_path, help='Path to the model.')
    parser.add_argument('--tensor_parallel_size', type=int,
                        default=default_args.tensor_parallel_size, help='Tensor parallel size.')
    parser.add_argument('--trust_remote_code', type=bool, default=default_args.trust_remote_code,
                        help='Whether to trust remote code.')
    parser.add_argument('--gpu_memory_utilization', type=float,
                        default=default_args.gpu_memory_utilization, help='GPU memory utilization.')
    parser.add_argument('--enforce_eager', type=bool, default=default_args.enforce_eager,
                        help='Whether to enforce eager execution.')
    parser.add_argument('--reorder_strategy', type=str,
                        default=default_args.reorder_strategy, help='Strategy for reordering graph nodes.')
    parser.add_argument('--mark_strategy', type=str, default=default_args.mark_strategy,
                        help='Strategy for descibe the marked graph nodes.explicit')
    parser.add_argument('--rag', type=bool, default=default_args.rag,
                        help='Whether to use RAG pipeline.')
    parser.add_argument('--reorder', type=bool, default=default_args.reorder,
                        help='Whether to use Reorder pipeline.')
    parser.add_argument('--reorder_sep', type=bool, default=default_args.reorder_sep,
                        help='Whether to use Reorder pipeline.')
    parser.add_argument('--emphasize', type=bool, default=default_args.emphasize,
                            help='Whether to use Reorder emphasize.')
    parser.add_argument('--importance_prompt', type=bool, default=default_args.importance_prompt,
                            help='Whether to use Reorder emphasize importance_prompt.')    
    parser.add_argument('--separate_inference_list', type=bool, default=default_args.separate_inference_list,
                            help='Whether to use separate inference_list.')    
    parser.add_argument('--prompt_engineering', type=str,
                        default=default_args.prompt_engineering, help='Strategy for prompt engineering, BAG, Algorithmic.')
    # parser.add_argument('--cot', type=bool, default=default_args.cot,
    #                         help='Whether to use cot.')        
    parser.add_argument('--description_format', type=str,
                        default=default_args.description_format, help='Strategy for description_format, BAG, Algorithmic.')
    args = parser.parse_args()
    return args
