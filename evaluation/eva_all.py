import argparse
import json
import os
from utils import read_json_files, preprocess_files, plot_similarity_results, plot_line_chart
from evaluate_model import evaluate_model

BASE_PATH = '../results_g/RAG_REORDER/'

def main():
    parser = argparse.ArgumentParser(description="Evaluate model similarity.")
    parser.add_argument('--directory', type=str, default=f'{BASE_PATH}Shortest Path Graph', help="Directory containing the JSON files")
    parser.add_argument('--graph_type', type=str, default="Shortest Path Graph", help="Type of graph (e.g., Shortest Path Graph, Max Flow Graph, Tree Structure Graph)")
    parser.add_argument('--output_file', type=str, default=f'{BASE_PATH}evaluation_results_re.json', help="Output file for the evaluation results")
    parser.add_argument('--output_pdf', type=str, default=f'{BASE_PATH}evaluation_results.pdf', help="Output file for the evaluation plot")
    args = parser.parse_args()

    files_data = read_json_files(args.directory)
    files_data = preprocess_files(files_data)
    
    overall_average, nodes_averages, question_averages = evaluate_model(args.directory, args.graph_type)
    nodes_averages = {k: v for k, v in sorted(nodes_averages.items(), key=lambda item: int(item[0]))}
    results = {
        "Overall Average Similarity": overall_average,
        "Average Similarity by Node Count": nodes_averages,
        "Average Similarity by Question Type": question_averages,
    }

    with open(args.output_file, 'w') as outfile:
        json.dump(results, outfile, indent=4)

    print("Overall Average Similarity:", overall_average)
    print("Average Similarity by Node Count:", nodes_averages)
    print("Average Similarity by Question Type:", question_averages)

    if nodes_averages:
        plot_line_chart(nodes_averages, 'Average similarity per node count', 'Node count', 'Average similarity', os.path.join(BASE_PATH, 'res_node_similarity.pdf'))

if __name__ == "__main__":
    main()
