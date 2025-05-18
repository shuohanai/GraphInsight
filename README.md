# 🌟 GraphInsight 🌟

​​GraphInsight​​ is a framework that enhances LLMs' graph comprehension by mitigating positional bias through strategic placement of critical structural information and lightweight external knowledge integration, achieving state-of-the-art performance on diverse graph tasks across varying scales. Code, benchmarks, and multi-step reasoning agent workflows included. 🚀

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

### 📏 Evaluation
```bash
python evaluation/eva_all_strategys.py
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
- 🔍 Specialized graph algorithms including:
  - 🛣️ Shortest path finding
  - 🌲 Tree structure analysis
  - 🔄 Graph traversal
  - 🎨 Graph coloring
  - 🔄 Hamiltonian cycles
  - 🌊 Max flow problems
  - 🔀 Eulerian paths
  - 🧩 Bipartite graph analysis

## 📄 License

See the LICENSE file for details.

## 📋 Requirements

See the requirements.txt file for dependencies.

## 📞 Contact

For questions and feedback about GraphInsight, please create an issue in the repository.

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