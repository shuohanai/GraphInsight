import argparse
import json
import os
import re
import numpy as np
from matplotlib import pyplot as plt
from utils import read_json_files, preprocess_files, plot_line_chart, plot_average_scores_vs_node_count
from evaluate_model import compute_similarity, evaluate_model

# BASE_PATH = '../results/Mistral-7B-Instruct-v0.2_sensi/'
BASE_PATH = '../results/Qwen2-7B-Instruct/'

def evaluate_all_directories(base_path, directories, graph_type):
    all_results = {}
    for directory in directories:
        dir_path = os.path.join(base_path, directory)
        graph_dir = os.path.join(dir_path, graph_type)
        files_data = read_json_files(graph_dir)
        files_data = preprocess_files(files_data)
        
        overall_average, nodes_averages, question_averages, structure_averages, local_qa_averages = evaluate_model(graph_dir, graph_type)
        nodes_averages = {k: v for k, v in sorted(nodes_averages.items(), key=lambda item: int(item[0]))}

        results = {
            "Overall Average Similarity": overall_average,
            "Average Similarity by Node Count": nodes_averages,
            "Average Similarity by Question Type": question_averages,
            "Average Structure QA Similarity": structure_averages,
            "Average Local QA Similarity": local_qa_averages
        }

        output_file = os.path.join(base_path, f'{directory}_evaluation_results_re.json')
        with open(output_file, 'w') as outfile:
            json.dump(results, outfile, indent=4)

        all_results[directory] = (nodes_averages, structure_averages, local_qa_averages)

        print(f"{directory} Overall Average Similarity:", overall_average)
        # print(f"{directory} Average Similarity by Node Count:", nodes_averages)
        # print(f"{directory} Average Similarity by Question Type:", question_averages)

    return all_results


def main():
    parser = argparse.ArgumentParser(description="Evaluate model similarity.")
    parser.add_argument('--base_directory', type=str, default=BASE_PATH, help="Base directory containing the JSON files")
    parser.add_argument('--graph_type', type=str, default="Shortest Path Graph", help="Type of graph (e.g., Shortest Path Graph, Max Flow Graph, Tree Structure Graph)")
    args = parser.parse_args()

    # 获取 base_directory 下的所有目录
    directories = [d for d in os.listdir(args.base_directory) if os.path.isdir(os.path.join(args.base_directory, d))]

    all_results = evaluate_all_directories(args.base_directory, directories, args.graph_type)
    
    # Combine results for plotting
    for directory, (nodes_averages, structure_averages, local_qa_averages) in all_results.items():
        plot_line_chart(
            nodes_averages,
            f'Average score vs node count - {directory}',
            'Node count',
            'Average similarity',
            os.path.join(args.base_directory, f'{directory}_res_node_similarity.pdf')
        )

    # Plot all directories in one chart
    plt.figure()
    for directory, (nodes_averages, structure_averages, local_qa_averages) in all_results.items():
        print('-------------directory----', directory)
        print('-------------nodes_averages----', nodes_averages)
        sorted_data = sorted(nodes_averages.items(), key=lambda x: int(x[0]))
        labels, values = zip(*sorted_data)
        plt.plot(labels, values, marker='o', linestyle='-', label=f'{directory} - Overall')

    plt.title('Average score vs node count')
    plt.xlabel('Node count')
    plt.ylabel('Average score')
    plt.xticks(rotation='vertical')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(args.base_directory, 'combined_res_node_similarity.pdf'))
    plt.clf()

    plot_average_scores_vs_node_count(all_results, args.base_directory)

if __name__ == "__main__":
    main()
