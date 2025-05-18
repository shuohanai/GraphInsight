from arg_parse import get_args
import json
import os
from pathlib import Path
from vllm import LLM, SamplingParams
from config import *
from reorder_graph_nodes import reorder_graph_nodes, reorder_baseline
from generate_prompt import generate_prompt, generate_engineering_prompt, generate_few_shot_prompting
from Query import Query
from RAGPipeline import RAGPipeline, Strategy
import reorder_separate
from Tools import construct_graph, get_Adjacency_format
from reorder_graph_edges import reorder_graph_edges

def main(args):
    sampling_params = SamplingParams(
        n=args.n,
        best_of=args.best_of,
        temperature=args.temperature,
        top_p=args.top_p,
        frequency_penalty=args.frequency_penalty,
        max_tokens=args.max_tokens,
    )

    llm = LLM(
        model=args.model_path,
        tensor_parallel_size=args.tensor_parallel_size,
        trust_remote_code=args.trust_remote_code,
        gpu_memory_utilization=args.gpu_memory_utilization,
        enforce_eager=args.enforce_eager,
        dtype='float16'
    )

    data_path = Path(DATA_PATH)
    json_files = list(data_path.glob("*.json"))
    
    # Ensure the base result directory exists
    base_result_path = Path(RESULT_PATH)
    if not base_result_path.exists():
        base_result_path.mkdir(parents=True)
    
    for json_file in json_files:
        print(f"Processing {json_file.name}")
        
        # Updated result file path
        result_file_path = os.path.join(RESULT_PATH, json_file.name)
        
        current_result_path_obj = Path(result_file_path)
        if current_result_path_obj.exists():
            print(f"{json_file.name} already exists!")
            continue
        
        with open(json_file, 'r') as fr:
            json_content = json.loads(fr.read())
        
        result_list = []
        for index, graph in enumerate(json_content):
            graph_name = graph.get("graph_name", "Unknown Graph")
            
            result_dic = {
                "dataset_name": json_file.name,
                "graph_index": index,
                "graph_name": graph_name
            }
            
            graph_description = graph["graph_description"]
            G = construct_graph(graph_description)
            structure_QAs = graph["QA"]["structure_qa"]
            
            if Full_QA:
                local_QAs = graph["QA"]["local_qa"]
                QAs = list(structure_QAs.values()) + list(local_QAs.values())
                QAs = list(map(Query, QAs))
            else:
                QAs = list(structure_QAs.values())
                QAs = list(map(Query, QAs))

            if args.reorder:
                if baseline_strategy in['bfs', 'dfs', 'shortest_path','random_walk']:
                    print(baseline_strategy)
                    graph_description = reorder_baseline(
                        graph_description, reverse_order=reverse_order, mark_strategy=args.mark_strategy, 
                        importance_threshold=importance_threshold, importance_prompt=importance_prompt, 
                        baseline_strategy=baseline_strategy)
                    
                if args.reorder_sep:
                    if args.mark_strategy == "edge_betweenness":
                        print("-------------edge_betweenness------------")
                        graph_description = reorder_graph_edges(
                            graph_description, mark_strategy=args.mark_strategy, 
                            importance_threshold=importance_threshold, importance_prompt=importance_prompt)            
                    else:
                        graph_description = reorder_separate.reorder_graph_nodes(
                            graph_description, mark_strategy=args.mark_strategy, 
                            importance_threshold=importance_threshold, importance_prompt=importance_prompt)
                else:
                    graph_description = reorder_graph_nodes(
                        graph_description, reverse_order=reverse_order, mark_strategy=args.mark_strategy, 
                        importance_threshold=importance_threshold, importance_prompt=importance_prompt)

            if args.description_format in ['Adjacency_matrix', 'Adjacency_list']:
                graph_description = get_Adjacency_format(graph_description, args.description_format)
                
            tokenizer = llm.get_tokenizer()
            promt_list = []
            for query in QAs:
                question_prompt = generate_prompt(query)
                if few_shot_prompting:
                    llm_input = graph_description+'\n' + generate_few_shot_prompting(query)
                    
                elif prompt_engineering in ['BAG','COT']:
                    llm_input = graph_description+'\n'+ generate_engineering_prompt(query, prompt_engineering)
                    
                elif args.rag:
                    pipeline = RAGPipeline(query, G)
                    if pipeline.get_strategy() == Strategy.NONE:
                        llm_input = graph_description+'\n'+question_prompt
                    else:
                        rag_prompt = pipeline.process()
                        llm_input = "This is a undirected graph.\n"+rag_prompt+'\n'+question_prompt
                               
                else:
                    llm_input = graph_description+'\n'+question_prompt
                    
                promt_list.append(llm_input)

                tokens = tokenizer.tokenize(llm_input)
                print(len(tokens), end=" ")
            
            if args.separate_inference_list:
                outputs = [llm.generate([prompt], sampling_params) for prompt in promt_list]
            else:
                outputs = llm.generate(promt_list, sampling_params)
                
            Answer = dict()
            for QA, Output in zip(QAs, outputs):
                llm_output = Output.outputs[0].text
                question = QA.question
                answer = QA.answer
                Answer[QA.type] = {
                    "Q": question,
                    "human": answer,
                    "GPT": llm_output
                }

            result_dic["Answer"] = Answer
            result_list.append(result_dic)

        with open(result_file_path, 'w', encoding='utf-8') as file:
            json.dump(result_list, file, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    args = get_args()
    main(args)