import re
import json
import numpy as np
from utils import clean_answer, extract_closest_number
import os
import math

def evaluate_model(directory):
    """Evaluates model answers against human answers from JSON files in the given directory.
    
    Processing steps:
    1. Loads JSON files containing question-answer pairs
    2. Computes similarity scores between human and model answers
    3. Categorizes results by node count and question types
    
    Returns overall average similarity and breakdowns by different categories.
    """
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

                            comparison_result = compute_similarity(human_answer, model_answer, question)
                            if question not in question_averages:
                                question_averages[question] = []
                            question_averages[question].append(comparison_result)
                            node_results.append(comparison_result)

                            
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
    """Computes the Levenshtein (edit) distance between two strings.
    
    The distance represents the minimum number of single-character operations 
    (insertions, deletions, substitutions) required to transform one string into another.
    
    Implements the Wagner-Fischer dynamic programming algorithm for efficient calculation.
    """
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

def number_similarity(human, gpt, question_type):
    """Calculates similarity between numerical answers.
    
    First extracts all numbers from both responses. Then computes relative error between
    the most relevant numbers from each response.
    
    Special handling for max_weight questions where we may need to find the maximum value
    in the response rather than using the first detected number.
    """
    human_matches = re.findall(r"[-+]?\d*\.\d+|\d+", human)
    gpt_matches = re.findall(r"[-+]?\d*\.\d+|\d+", gpt)
    
    if human_matches and gpt_matches:
        if question_type == "max_weight":
            human_value = float(human_matches[0] if len(human_matches) > 0 else 0)
            gpt_value = float(gpt_matches[0] if len(gpt_matches) > 0 else 0)
            
            if len(gpt_matches) > 1 and gpt_value < float(human_value) / 2:
                gpt_value = max(float(num) for num in gpt_matches)
        else:
            human_value = float(human_matches[-1])
            gpt_value = float(gpt_matches[-1])
            
        if human_value != 0:
            relative_error = abs(human_value - gpt_value) / abs(human_value)
            score = max(0, min(1, 1 - relative_error))
            return score
    return 0.0

def extract_boolean(text):
    """Extracts boolean values from various text formats.
    
    Handles different forms of boolean indicators:
    1. Explicit boolean values (True/False)
    2. Yes/No responses at the start of text
    3. Affirmative/negative expressions within text
    
    Also checks for negation words that might reverse the meaning.
    Returns True, False, or None if no clear boolean value can be determined.
    """
    if isinstance(text, bool):
        return text

    if isinstance(text, (int, float)):
        return bool(text)

    if isinstance(text, str):
        first_sentence = text.strip().split('.')[0].strip()
        first_line = text.strip().split('\n')[0].strip()
        
        text_to_check = first_line if len(first_line) <= len(first_sentence) else first_sentence
        text_lower = text_to_check.lower()
        
        if text_lower.startswith(('yes', 'y', 'true', 'correct')):
            return True
        if text_lower.startswith(('no', 'n', 'false', 'incorrect')):
            return False
            
        if any(word in text_lower for word in ['yes', 'correct', 'true', 'indeed']):
            if any(neg in text_lower for neg in ['not ', "isn't", 'isnt', 'cannot', "can't", 'cant']):
                return False
            return True
        if any(word in text_lower for word in ['no', 'incorrect', 'false']):
            return False

    if not text:
         return False

    return None

def boolean_similarity(human, gpt, question_type):
    """Compares boolean answers for similarity.
    
    Two-stage approach:
    1. First attempts to extract clear boolean values from both responses
    2. If extraction fails, falls back to pattern matching in the text
    
    Returns 1.0 for matching boolean values, 0.0 for mismatches.
    """
    human_bool = extract_boolean(human)
    gpt_bool = extract_boolean(gpt)

    if human_bool is not None and gpt_bool is not None:
        return 1.0 if human_bool == gpt_bool else 0.0
    
    if isinstance(human, str) and isinstance(gpt, str):
        human_lower = human.lower().strip()
        gpt_lower = gpt.lower().strip()
        
        human_yes = "yes" in human_lower and "no" not in human_lower
        human_no = "no" in human_lower and "yes" not in human_lower
        
        gpt_yes = "yes" in gpt_lower and not any(neg in gpt_lower for neg in ["not yes", "isn't yes", "isnt yes"])
        gpt_no = "no" in gpt_lower and not any(neg in gpt_lower for neg in ["not no", "isn't no", "isnt no"])
        
        if (human_yes and gpt_yes) or (human_no and gpt_no):
            return 1.0
    
    return 0.0

def neighbor_nodes_similarity(human, gpt, question_type):
    """Calculates similarity for node set answers.
    
    Extracts all numerical node IDs from both responses, then computes the ratio
    of overlapping nodes to the total reference (human) nodes.
    
    This provides a measure of recall - what fraction of the correct nodes were identified.
    """
    human_numbers = set(re.findall(r"[-+]?\d*\.\d+|\d+", human))
    gpt_numbers = set(re.findall(r"[-+]?\d*\.\d+|\d+", gpt))
    if not human_numbers:
        return 0.0
    common_numbers = human_numbers.intersection(gpt_numbers)
    return len(common_numbers) / len(human_numbers)

def text_similarity(human, gpt, question_type):
    """Measures text similarity between responses.
    
    Uses two approaches:
    1. Direct substring containment check (perfect match if one contains the other)
    2. Normalized Levenshtein distance for partial matching
    
    Returns a score between 0.0 and 1.0, with 1.0 indicating identical content.
    """
    if human in gpt or gpt in human:
        return 1.0
    return 1 - (levenshtein_distance(human, gpt) /len(human))

def degree_vs_similarity(human, gpt, question_type):
    """Evaluates similarity for degree comparison questions.
    
    Specifically handles questions about comparing node degrees.
    Checks if both responses reach the same yes/no conclusion.
    
    Accommodates various formats for expressing affirmative or negative answers.
    """
    human_lower = human.lower().strip()
    gpt_lower = gpt.lower().strip()
    
    human_yes = human_lower in ['yes', 'y', 'true', '1']
    human_no = human_lower in ['no', 'n', 'false', '0']
    
    gpt_yes = "yes" in gpt_lower
    gpt_no = "no" in gpt_lower and not ("not" in gpt_lower and "no" not in gpt_lower)
    
    if (human_yes and gpt_yes) or (human_no and gpt_no):
        return 1.0
    return 0.0

def compute_similarity(human, gpt, question_type):
    """Routes similarity computation to appropriate specialized functions based on question type.
    
    First applies preprocessing to non-boolean questions to extract relevant parts.
    Then selects the appropriate similarity metric based on question category.
    
    Supports various answer formats including:
    - Numeric values (e.g., node count, weights)
    - Boolean responses (e.g., connectivity checks)
    - Node sets (e.g., neighboring nodes)
    - Text comparisons
    """
    boolean_question_types = ["is_connected", "direct_connection", "is_even_degree", 
                             "is_leaf_node", "exist_cycle", "common_neighbors"]
    
    if question_type not in boolean_question_types:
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
    }
    
    if question_type in similarity_functions:
        return similarity_functions[question_type](human, gpt, question_type)
    return 0.0