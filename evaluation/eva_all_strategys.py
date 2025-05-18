import argparse
import json
import os
import re
import csv
import numpy as np
from matplotlib import pyplot as plt
from utils import read_json_files, preprocess_files, plot_line_chart, plot_average_scores_vs_node_count
from evaluate_model import compute_similarity, evaluate_model

BASE_PATH = '../results_reorder_strategies/vicuna-7b-v1.1/'

def calculate_average(dictionary):
    if not dictionary:
        return 0
    return sum(dictionary.values()) / len(dictionary)

def evaluate_all_directories(base_path, directories):
    """Evaluates all specified directories, calculates average similarities, and saves results to JSON and CSV files"""
    all_results = {}
    csv_file_path = os.path.join(base_path, 'overall_average_similarity.csv')

    with open(csv_file_path, 'w', newline='') as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(['Directory', 'Overall Average Similarity', 'Average Structure QA Similarity', 'Average Local QA Similarity'])

        for directory in directories:
            dir_path = os.path.join(base_path, directory)
            files_data = read_json_files(dir_path)
            files_data = preprocess_files(files_data)
            
            overall_average, nodes_averages, question_averages, structure_averages, local_qa_averages = evaluate_model(dir_path)
            nodes_averages = {k: v for k, v in sorted(nodes_averages.items(), key=lambda item: int(item[0]))}

            avg_structure_qa_similarity = calculate_average(structure_averages)
            avg_local_qa_similarity = calculate_average(local_qa_averages)

            results = {
                "Overall Average Similarity": overall_average,
                "Average Similarity by Node Count": nodes_averages,
                "Average Similarity by Question Type": question_averages,
                "Average Structure QA Similarity": structure_averages,
                "Average Local QA Similarity": local_qa_averages
            }

            output_file = os.path.join(base_path, f'{directory}_evaluation_results.json')
            with open(output_file, 'w') as outfile:
                json.dump(results, outfile, indent=4)

            all_results[directory] = (nodes_averages, structure_averages, local_qa_averages)

            print(f"{directory} Overall Average Similarity:", overall_average)
            print(f"{directory} Average Structure QA Similarity:", avg_structure_qa_similarity)
            print(f"{directory} Average Local QA Similarity:", avg_local_qa_similarity)
            
            csvwriter.writerow([directory, overall_average, avg_structure_qa_similarity, avg_local_qa_similarity])

    return all_results

def main():
    parser = argparse.ArgumentParser(description="Evaluate model similarity.")
    parser.add_argument('--base_directory', type=str, default=BASE_PATH, help="Base directory containing the JSON files")
    args = parser.parse_args()

    directories = [d for d in os.listdir(args.base_directory) if os.path.isdir(os.path.join(args.base_directory, d))]

    all_results = evaluate_all_directories(args.base_directory, directories)
    
    for directory, (nodes_averages, structure_averages, local_qa_averages) in all_results.items():
        plot_line_chart(
            nodes_averages,
            f'Average score vs node count - {directory}',
            'Node count',
            'Average similarity',
            os.path.join(args.base_directory, f'{directory}_res_node_similarity.pdf')
        )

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

    fig, ax = plt.subplots(figsize=(10, 8)) 
    colors = plt.get_cmap('tab10').colors

    plt.rcParams['font.family'] = 'serif'

    for i, (directory, (nodes_averages, structure_averages, local_qa_averages)) in enumerate(all_results.items()):
        sorted_data = sorted(nodes_averages.items(), key=lambda x: int(x[0]))
        labels, values = zip(*sorted_data)
        labels = [int(label) for label in labels]
        
        ax.plot(labels, values, label=f'{directory}', color=colors[i % len(colors)], linewidth=4, zorder=1)
        
        ax.scatter(labels, values, s=150, edgecolor='black', linewidth=2.9, color=colors[i % len(colors)], marker='s', zorder=2)

    ax.set_xlabel('Node count', fontsize=25, fontweight='bold')
    ax.set_ylabel('Score', fontsize=25, fontweight='bold')

    handles, labels = ax.get_legend_handles_labels()

    sorted_handles_labels = sorted(zip(handles, labels), key=lambda x: x[1], reverse=True)
    handles, labels = zip(*sorted_handles_labels)

    ax.legend(handles, labels, fontsize=20, loc='best')

    ax.grid(True, linestyle='--', alpha=0.6)

    ax.tick_params(axis='x', labelsize=25)
    ax.tick_params(axis='y', labelsize=25)

    ax.xaxis.label.set_fontweight('bold')
    ax.yaxis.label.set_fontweight('bold')

    ax.spines['bottom'].set_linewidth(2)
    ax.spines['left'].set_linewidth(2)

    ax.set_facecolor((1, 1, 1, 0.8))

    plt.tight_layout()

    plt.savefig(os.path.join(args.base_directory, 'com_res.pdf'), format='pdf', dpi=300)
    plt.show()

    plot_average_scores_vs_node_count(all_results, args.base_directory)

if __name__ == "__main__":
    main()