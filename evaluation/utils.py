import os
import json
import re
import matplotlib.pyplot as plt

def read_json_files(directory):
    files_data = []
    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            with open(os.path.join(directory, filename), 'r') as f:
                try:
                    data = json.load(f)
                    if isinstance(data, list):
                        files_data.extend(data)
                    elif isinstance(data, dict):
                        files_data.append(data)
                    else:
                        print(f"Unexpected data type in file {filename}: {type(data)}")
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON from file {filename}: {e}")
    return files_data

def preprocess_files(files_data):
    for data in files_data:
        if isinstance(data, dict):
            answers = data.get('Answer', {})
            for question, answer in answers.items():
                if 'human' not in answer:
                    answer['human'] = None  # 或者填充其他默认值
    return files_data

def clean_answer(answer, question_type):
    if isinstance(answer, str):
        answer = re.sub(r'[\W_]', ' ', answer)
        if question_type in ["is_connected", "direct_connection", "is_even_degree", "is_leaf_node", "common_neighbors"]:
            answer = re.sub(r'node', '', answer, flags=re.IGNORECASE)
        answer = answer.strip().lower()
    else:
        answer = str(answer)
    return answer

def extract_closest_number(answer, keywords):
    numbers = re.findall(r'[-+]?\d*\.\d+|\d+', answer)
    if not numbers:
        return None
    min_distance = float('inf')
    closest_number = None
    for keyword in keywords:
        keyword_pos = answer.find(keyword)
        if keyword_pos != -1:
            for number in numbers:
                number_pos = answer.find(number)
                distance = abs(number_pos - keyword_pos)
                if distance < min_distance:
                    min_distance = distance
                    closest_number = float(number)
    if closest_number is not None:
        return closest_number
    return float(numbers[0]) if numbers else None


def plot_similarity_results(question_averages, local_qa_averages, output_pdf):
    fig, ax = plt.subplots()
    question_types = list(question_averages.keys())
    question_values = list(question_averages.values())
    local_qa_types = list(local_qa_averages.keys())
    local_qa_values = list(local_qa_averages.values())
    ax.barh(question_types, question_values, color='blue', alpha=0.7, label='Question Type')
    ax.barh(local_qa_types, local_qa_values, color='green', alpha=0.7, label='Local QA Type')
    ax.set_xlabel('Similarity')
    ax.set_title('Average Similarity by Question Type and Local QA Type')
    ax.legend()
    plt.savefig(output_pdf)
    plt.show()

def plot_line_chart(data, title, xlabel, ylabel, filename):
    sorted_data = sorted(data.items(), key=lambda x: int(x[0]))  # 按节点数量排序
    labels, values = zip(*sorted_data)
    plt.plot(labels, values, marker='o', linestyle='-', color='b')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation='vertical')
    plt.tight_layout()
    plt.savefig(filename)
    plt.clf()

def plot_average_scores_vs_node_count(all_results, base_directory):
    # Plot structure QA similarity vs node count
    plt.figure()
    for directory, (nodes_averages, structure_averages, local_qa_averages) in all_results.items():
        labels = sorted(structure_averages.keys(), key=lambda x: int(x))
        structure_values = [structure_averages[label] for label in labels]
        # print('---------------structure_averages----', all_results)

        plt.plot(labels, structure_values, marker='o', linestyle='-', label=f'{directory} - Structure QA')

    plt.title('Average Structure QA score vs Node count')
    plt.xlabel('Node count')
    plt.ylabel('Average score')
    plt.xticks(rotation='vertical')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(base_directory, 'structure_qa_vs_node_count.pdf'))
    plt.clf()

    # Plot local QA similarity vs node count
    plt.figure()
    for directory, (nodes_averages, structure_averages, local_qa_averages) in all_results.items():
        labels = sorted(local_qa_averages.keys(), key=lambda x: int(x))
        local_values = [local_qa_averages[label] for label in labels]
        plt.plot(labels, local_values, marker='o', linestyle='-', label=f'{directory} - Local QA')

    plt.title('Average Local QA score vs Node count')
    plt.xlabel('Node count')
    plt.ylabel('Average score')
    plt.xticks(rotation='vertical')
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(base_directory, 'local_qa_vs_node_count.pdf'))
    plt.clf()