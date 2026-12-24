# 🌟 GraphInsight 🌟

​​GraphInsight​​ is a framework that enhances LLMs' graph comprehension by mitigating positional bias through strategic placement of critical structural information and lightweight external knowledge integration, achieving state-of-the-art performance on diverse graph tasks across varying scales. 🚀

## 📑 Paper

**GraphInsight: Unlocking Insights in Large Language Models for Graph Structure Understanding**

The Annual Meeting of the Association for Computational Linguistics (Main Conference), 2025.

📎 [Paper Link](https://arxiv.org/abs/2409.03258)

## 🛠️ Installation

```bash
pip install -r requirements.txt
```

## 🔄 Usage

### 📊 Dataset Generation
```bash
python create_data/create_data.py
```

### 🧠 Model Inference
```bash
python main.py
```

## 📁 Project Structure

### 📌 Core Files
- `main.py` - Main script for running inference on graph data 🏃‍♂️
- `arg_parse.py` - Command line argument parser 💻
- `default_args.py` - Default parameter settings ⚙️
- `config.py` - Configuration settings (except for command line parameters) ⚙️
- `generate_prompt.py` - Logic for generating prompts to LLMs 💬
- `Query.py` - Query handling and processing 🔍
- `RAGPipeline.py` - Implementation of the Retrieval-Augmented Generation pipeline 🔄
- `Tools.py` - Utility functions and helper tools 🧰

### 🔧 Graph Processing
- `reorder_graph_edges.py` - Algorithms for reordering graph edges 🔗
- `reorder_graph_nodes.py` - Algorithms for reordering graph nodes 🔄
- `reorder_separate.py` - Implementation of separate reordering strategies 🔀

### 🧪 Data Creation
- `create_data/create_data.py` - Main script for dataset generation 📊
- `create_data/GraphDataProcessor.py` - Processing graph data 🔄
- `create_data/GraphDatasetGenerator.py` - General graph dataset generation 📈

### 📊 Evaluation
- `evaluation/eva_all_strategys.py` - Comprehensive evaluation of all strategies 📏
- `evaluation/evaluate_model.py` - Model evaluation utilities 🧮
- `evaluation/utils.py` - Helper functions for evaluation scripts 🛠️

### 💾 Data
- `Graphs/` - Directory containing graph datasets (JSON format) 📂

## ✨ Features

- 🔄 Dynamic graph reordering for improved LLM reasoning
- 🧠 RAG pipeline for enhanced graph understanding
- 📊 Comprehensive evaluation framework
- ⚙️ Customizable parameters and configurations
- 📈 Support for various graph types and query formats


## 📄 License

See the LICENSE file for details.

## 📋 Requirements

See the requirements.txt file for dependencies.

## Supplementary Notes

Here we provide further details on the experimental configurations of GraphInsight.


### Configurations

Two configurations of GraphInsight were explored at different stages of experimentation:

| Configuration | Macro-level Tasks | Micro-level Tasks |
|---|---|---|
| Extended | Reorganization + Selective GraphRAG | Reorganization + GraphRAG |
| Task-specific | Reorganization only | Reorganization + GraphRAG |

In the extended configuration, GraphRAG is not applied uniformly to all macro-level tasks. It is invoked only for those involving specific node or edge information.

### Configuration Used for Each Result

| Result | Configuration | Purpose |
|---|---|---|
| Table 1 (Overall Performance) | Extended | To explore the performance GraphInsight can attain when GraphRAG is also available to selected macro-level tasks |
| Table 2 (Ablation Study) | Task-specific | To analyze the contributions of reorganization and GraphRAG separately |
| Figures 8–12 (task-level heatmaps in the Appendix) | Task-specific | Consistent with the ablation setting in Table 2 |

The experimental setting in Figure 4 limits RAG to graphs with more than 30 nodes because retrieval can reduce the performance of smaller LLMs on small graphs, and the ablation in Figure 7 evaluates the effect of RAG across all graph sizes.

### Revised Table 6 (Appendix): Method Rankings

| Model | Task | Raw Seq. | CoT | FS | BAG | BFS | DFS | SP | AL | AM | GraphInsight |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Llama-3-8B-Instruct-262k | Overall | 2 | 9 | 8 | 7 | 4 | 3 | 5 | 6 | 10 | 1 |
| Llama-3-8B-Instruct-262k | Macro | 3 | 6 | 9 | 8 | 4 | 2 | 5 | 7 | 10 | 1 |
| Llama-3-8B-Instruct-262k | Micro | 2 | 10 | 8 | 7 | 4 | 3 | 5 | 6 | 9 | 1 |
| Meta-Llama-3-8B-Instruct | Overall | 5 | 6 | 8 | 7 | 4 | 2 | 3 | 9 | 10 | 1 |
| Meta-Llama-3-8B-Instruct | Macro | 4 | 7 | 9 | 8 | 3 | 5 | 2 | 6 | 10 | 1 |
| Meta-Llama-3-8B-Instruct | Micro | 6 | 3 | 8 | 7 | 4 | 2 | 5 | 9 | 10 | 1 |
| Mistral-7B-Instruct-v0.2 | Overall | 5 | 7 | 9 | 8 | 4 | 3 | 2 | 6 | 10 | 1 |
| Mistral-7B-Instruct-v0.2 | Macro | 3 | 8 | 2 | 9 | 5 | 6 | 3 | 7 | 10 | 1 |
| Mistral-7B-Instruct-v0.2 | Micro | 7 | 2 | 9 | 3 | 6 | 4 | 5 | 8 | 10 | 1 |
| Qwen2-7B-Instruct | Overall | 4 | 3 | 6 | 2 | 7 | 9 | 8 | 5 | 10 | 1 |
| Qwen2-7B-Instruct | Macro | 6 | 7 | 8 | 1 | 3 | 5 | 4 | 9 | 10 | 2 |
| Qwen2-7B-Instruct | Micro | 4 | 3 | 5 | 6 | 7 | 8 | 9 | 2 | 10 | 1 |
| Vicuna-7B-v1.1 | Overall | 5 | 6 | 8 | 7 | 4 | 2 | 2 | 9 | 10 | 1 |
| Vicuna-7B-v1.1 | Macro | 2 | 6 | 8 | 7 | 3 | 5 | 4 | 9 | 10 | 1 |
| Vicuna-7B-v1.1 | Micro | 5 | 7 | 6 | 8 | 4 | 2 | 3 | 9 | 10 | 1 |

## 📧 Contact

For questions and feedback about GraphInsight, please contact shuo.han@mail.ustc.edu.cn.

---

📚 **Cite our paper:**

```bibtex
@inproceedings{graphinsight2025,
  title={GraphInsight: Unlocking Insights in Large Language Models for Graph Structure Understanding},
  author={Authors},
  booktitle={The Annual Meeting of the Association for Computational Linguistics (Main Conference)},
  year={2025}
}
```
