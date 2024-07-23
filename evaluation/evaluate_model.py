import re
import json
import numpy as np
from utils import clean_answer, extract_closest_number
import os
import math

def evaluate_model(directory, graph_type):
    nodes_averages = {}
    question_averages = {}
    structure_qa_averages = {}
    local_qa_averages = {}
    all_results = []

    structure_questions = {"node_number", "is_connected", "exist_cycle", "max_weight", "max_n_degree_node"}
    local_qa_questions = {"direct_connection", "node_degree", "is_leaf_node", "is_even_degree", "neighbor_nodes", "common_neighbors", "degree_vs", "edge_weight"}

    for filename in os.listdir(directory):
        if filename.endswith(".json"):
            graph_node_count = re.findall(r'\d+', filename)
            node_key = graph_node_count[0] if graph_node_count else 'unknown'
            with open(os.path.join(directory, filename), 'r') as f:
                try:
                    data = json.load(f)
                    if isinstance(data, dict):
                        data = [data]
                    if not isinstance(data, list):
                        continue

                    node_results = []
                    for graph_data in data:
                        answers = graph_data.get('Answer', {})
                        for question, answer in answers.items():
                            human_answer = answer['human']
                            model_answer = answer.get('GPT', '')

                            comparison_result = compute_similarity(human_answer, model_answer, question, graph_type)
                            if question not in question_averages:
                                question_averages[question] = []
                            question_averages[question].append(comparison_result)
                            node_results.append(comparison_result)

                            # 分类统计
                            if question in structure_questions:
                                if node_key not in structure_qa_averages:
                                    structure_qa_averages[node_key] = []
                                structure_qa_averages[node_key].append(comparison_result)
                            elif question in local_qa_questions:
                                if node_key not in local_qa_averages:
                                    local_qa_averages[node_key] = []
                                local_qa_averages[node_key].append(comparison_result)

                    if node_key not in nodes_averages:
                        nodes_averages[node_key] = []
                    avg_result = np.mean(node_results) if node_results else 0.0
                    nodes_averages[node_key].append(avg_result)
                    all_results.append(avg_result)
                except json.JSONDecodeError as e:
                    print(f"Error decoding JSON from file {filename}: {e}")

    overall_average = np.mean(all_results) if all_results else 0.0

    for key, values in nodes_averages.items():
        nodes_averages[key] = np.mean(values)
    for key, values in question_averages.items():
        question_averages[key] = np.mean(values)
    for key, values in structure_qa_averages.items():
        structure_qa_averages[key] = np.mean(values) if values else 0.0
    for key, values in local_qa_averages.items():
        local_qa_averages[key] = np.mean(values) if values else 0.0

    return overall_average, nodes_averages, question_averages, structure_qa_averages, local_qa_averages



def levenshtein_distance(a, b):
    if len(a) < len(b):
        return levenshtein_distance(b, a)
    if len(b) == 0:
        return len(a)
    previous_row = range(len(b) + 1)
    for i, c1 in enumerate(a):
        current_row = [i + 1]
        for j, c2 in enumerate(b):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]

def number_similarity(human, gpt, question_type, graph_type=None):
    human_matches = re.findall(r"[-+]?\d*\.\d+|\d+", human)
    gpt_matches = re.findall(r"[-+]?\d*\.\d+|\d+", gpt)
    if human_matches and gpt_matches:
        human_value = float(human_matches[-1])
        gpt_value = float(gpt_matches[-1])
        if human_value != 0:
            relative_error = abs(human_value - gpt_value) / abs(human_value)
            score = max(0, min(1, 1 - relative_error))
            return score
    return 0.0

def boolean_similarity(human, gpt, question_type, graph_type=None):
    if ("yes" in human.lower() and "yes" in gpt.lower()) or ("no" in human.lower() and "no" in gpt.lower()):
        return 1.0
    return 0.0

def neighbor_nodes_similarity(human, gpt, question_type, graph_type=None):
    human_numbers = set(re.findall(r"[-+]?\d*\.\d+|\d+", human))
    gpt_numbers = set(re.findall(r"[-+]?\d*\.\d+|\d+", gpt))
    if not human_numbers:
        return 0.0
    common_numbers = human_numbers.intersection(gpt_numbers)
    return len(common_numbers) / len(human_numbers)

def text_similarity(human, gpt, question_type, graph_type=None):
    if human in gpt or gpt in human:
        return 1.0
    return 1 - (levenshtein_distance(human, gpt) /len(human))

def degree_vs_similarity(human, gpt, question_type, graph_type=None):
    if ("yes" in human.lower() and "yes" in gpt.lower()) or ("no" in human.lower() and "no" in gpt.lower())or ("y" in human.lower() and "yes" in gpt.lower()) or ("n" in human.lower() and "no" in gpt.lower()):
        return 1.0
    return 0.0


def shortest_path_graph_similarity(gpt):
    gpt_value_match = re.search(r'"distance":\s*(\d+)', gpt)
    if gpt_value_match:
        return [float(gpt_value_match.group(1))]
    return [float(value) for value in re.findall(r"[-+]?\d*\.\d+|\d+", gpt)]

def max_flow_graph_similarity(gpt):
    gpt_value_match = re.search(r'"max_flow":\s*(\d+)', gpt)
    if gpt_value_match:
        return [float(gpt_value_match.group(1))]
    return [float(value) for value in re.findall(r"[-+]?\d*\.\d+|\d+", gpt)]

def tree_structure_graph_similarity(human, gpt):
    if ("yes" in human.lower() and "yes" in gpt.lower()) or ("no" in human.lower() and "no" in gpt.lower()):
        return 1.0
    return 0.0

GRAPH_SIMILARITY_FUNCTIONS = {
    "Shortest Path Graph": shortest_path_graph_similarity,
    "Max Flow Graph": max_flow_graph_similarity,
    "Tree Structure Graph": tree_structure_graph_similarity,
}

def graph_similarity(human, gpt, question_type, graph_type=None):
    human_value_match = re.search(r'length\s+(\d+)', human)
    if human_value_match:
        human_value = float(human_value_match.group(1))
    else:
        return 0.0

    if graph_type == "Tree Structure Graph":
        return GRAPH_SIMILARITY_FUNCTIONS[graph_type](human, gpt)
    
    gpt_values = GRAPH_SIMILARITY_FUNCTIONS.get(graph_type, lambda x: [])(gpt)

    if gpt_values:
        similarities = [
            1 - abs(human_value - gpt_value) / max(abs(human_value), abs(gpt_value))
            for gpt_value in (gpt_values[0], gpt_values[-1], gpt_values[0]) if gpt_values
        ]
        return max(similarities)
    return 0.0

def compute_similarity(human, gpt, question_type, graph_type=None):
    human = clean_answer(human, question_type)
    gpt = clean_answer(gpt, question_type)

    similarity_functions = {
        "node_number": number_similarity,
        "max_weight": number_similarity,
        "node_degree": number_similarity,
        "degree_vs": degree_vs_similarity,
        "is_connected": boolean_similarity,
        "direct_connection": boolean_similarity,
        "is_even_degree": boolean_similarity,
        "is_leaf_node": boolean_similarity,
        "exist_cycle": boolean_similarity,
        "common_neighbors": boolean_similarity,
        "neighbor_nodes": neighbor_nodes_similarity,
        "max_n_degree_node": neighbor_nodes_similarity,
        "edge_weight": number_similarity,
        "Shortest Path Graph": graph_similarity,
        "Max Flow Graph": graph_similarity,
        "Tree Structure Graph": graph_similarity,
    }

    if question_type in similarity_functions:
        return similarity_functions[question_type](human, gpt, question_type, graph_type)
    return 0.0
