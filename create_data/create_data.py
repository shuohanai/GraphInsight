import json
import os
from pathlib import Path
from GraphDatasetGenerator import GraphDatasetGenerator
from GraphDataProcessor import GraphDataProcessor

def main():
    """Generate graph datasets and save them as JSON files."""
    # Configuration
    SAVE_DIR = "../Graphs/"
    num_graphs = 25
    graph_types = ["random", "connected", "tree"]
    
    # Create base directory if it doesn't exist
    base_path = Path(SAVE_DIR)
    if not base_path.exists():
        base_path.mkdir(parents=True)
    
    node_counts = list(range(15, 201, 15))
    
    for graph_type in graph_types:
        type_dir = base_path / graph_type
        if not type_dir.exists():
            type_dir.mkdir(parents=True)
            
        print(f"Generating {graph_type} graphs...")
        
        for node_count in node_counts:
            generator = GraphDatasetGenerator(
                num_graphs=num_graphs, 
                num_nodes=node_count,
                edge_ratio_range=(0.05, 0.10)
            )
            
            # Generate and process graphs
            graphs = generator.generate(graph_type)
            processor = GraphDataProcessor(graphs, graph_name=f"{graph_type.capitalize()} Graph")
            graph_data = processor.graph_to_text()
            
            save_path = type_dir / f"graph_{node_count}.json"
            with open(save_path, 'w', encoding='utf-8') as file:
                json.dump(graph_data, file, ensure_ascii=False, indent=2)
            
            print(f"  Created {graph_type} graph with {node_count} nodes")
    
    print("Graph generation completed!")

if __name__ == "__main__":
    main()