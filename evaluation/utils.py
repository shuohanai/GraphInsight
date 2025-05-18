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

import matplotlib.pyplot as plt

import os
from matplotlib.ticker import MultipleLocator

# 设置全局字体为 DejaVu Serif
plt.rcParams['font.family'] = 'DejaVu Serif'

def plot_average_scores_vs_node_count(all_results, base_directory):
    # Plot structure QA similarity vs node count
    fig, ax = plt.subplots(figsize=(12, 10))  # 增加图表尺寸
    colors = plt.get_cmap('tab10').colors  # 使用tab10颜色映射

    for i, (directory, (nodes_averages, structure_averages, local_qa_averages)) in enumerate(all_results.items()):
        labels = sorted(structure_averages.keys(), key=lambda x: int(x))
        structure_values = [structure_averages[label] for label in labels]
        
        # 绘制曲线
        ax.plot(labels, structure_values, label=f'{directory}', color=colors[i % len(colors)], linewidth=4, zorder=1)
        
        # 绘制加粗的数据点
        ax.scatter(labels, structure_values, s=150, edgecolor='black', linewidth=2.9, color=colors[i % len(colors)], zorder=2)

    # 设置横轴刻度间距为25
    ax.xaxis.set_major_locator(MultipleLocator(25))

    # 添加图例、标签和标题
    ax.set_xlabel('Node count', fontsize=27, fontweight='bold')
    ax.set_ylabel('Average score', fontsize=27, fontweight='bold')

    # 获取图例句柄和标签
    handles, labels = ax.get_legend_handles_labels()

    # 按标签降序排序
    sorted_handles_labels = sorted(zip(handles, labels), key=lambda x: x[1], reverse=True)
    handles, labels = zip(*sorted_handles_labels)

    # 添加排序后的图例
    ax.legend(handles, labels, fontsize=22, loc='best')

    ax.grid(True, linestyle='--', alpha=0.6)

    # 设置 x 和 y 轴刻度标签的字体大小
    ax.tick_params(axis='x', labelsize=27)
    ax.tick_params(axis='y', labelsize=27)

    # 设置 x 和 y 轴刻度标签的字体粗细
    ax.xaxis.label.set_fontweight('bold')
    ax.yaxis.label.set_fontweight('bold')

    # 设置坐标轴样式
    ax.spines['bottom'].set_linewidth(2)
    ax.spines['left'].set_linewidth(2)

    # 设置背景颜色并保留网格
    ax.set_facecolor((1, 1, 1, 0.8))  # 设置背景颜色为白色，透明度为0.8

    # 调整布局
    plt.tight_layout(pad=3.0)  # 增加布局的填充

    # 保存图像
    plt.savefig(os.path.join(base_directory, 'structure_qa_vs_node_count.pdf'), format='pdf', dpi=300)
    plt.clf()

    # Plot local QA similarity vs node count
    fig, ax = plt.subplots(figsize=(12, 10))  # 增加图表尺寸
    colors = plt.get_cmap('tab10').colors  # 使用tab10颜色映射

    for i, (directory, (nodes_averages, structure_averages, local_qa_averages)) in enumerate(all_results.items()):
        labels = sorted(local_qa_averages.keys(), key=lambda x: int(x))
        local_values = [local_qa_averages[label] for label in labels]
        
        # 绘制曲线
        ax.plot(labels, local_values, label=f'{directory}', color=colors[i % len(colors)], linewidth=4, zorder=1)
        
        # 绘制加粗的数据点
        ax.scatter(labels, local_values, s=150, edgecolor='black', linewidth=2.9, color=colors[i % len(colors)], zorder=2)

    # 设置横轴刻度间距为25
    ax.xaxis.set_major_locator(MultipleLocator(25))

    # 添加图例、标签和标题
    ax.set_xlabel('Node count', fontsize=27, fontweight='bold')
    ax.set_ylabel('Score', fontsize=27, fontweight='bold')

    # 获取图例句柄和标签
    handles, labels = ax.get_legend_handles_labels()

    # 按标签降序排序
    sorted_handles_labels = sorted(zip(handles, labels), key=lambda x: x[1], reverse=True)
    handles, labels = zip(*sorted_handles_labels)

    # 添加排序后的图例
    ax.legend(handles, labels, fontsize=22, loc='best')

    ax.grid(True, linestyle='--', alpha=0.6)

    # 设置 x 和 y 轴刻度标签的字体大小
    ax.tick_params(axis='x', labelsize=27)
    ax.tick_params(axis='y', labelsize=27)

    # 设置 x 和 y 轴刻度标签的字体粗细
    ax.xaxis.label.set_fontweight('bold')
    ax.yaxis.label.set_fontweight('bold')

    # 设置坐标轴样式
    ax.spines['bottom'].set_linewidth(2)
    ax.spines['left'].set_linewidth(2)

    # 设置背景颜色并保留网格
    ax.set_facecolor((1, 1, 1, 0.8))  # 设置背景颜色为白色，透明度为0.8

    # 调整布局
    plt.tight_layout(pad=3.0)  # 增加布局的填充

    # 保存图像
    plt.savefig(os.path.join(base_directory, 'local_qa_vs_node_count.pdf'), format='pdf', dpi=300)
    plt.clf()