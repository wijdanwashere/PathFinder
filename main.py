import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from data_loader import load_data
from graph_builder import build_graph
from distance_calcutor import calculate_distances_and_times
from pathfind_algo import compare_pathfinding_algorithms


from visual_path import visualize_path# Step 1: Load and preprocess data
data = load_data()

# Step 2: Build the graph
graph = build_graph(data)

# Step 3: Add distances to the graph
# calculate_distances_and_times(graph, data)

# Step 4: Visualize the graph
# def visualize_graph(graph):
#     """Visualize the graph with distances and enhanced readability."""
#     pos = nx.get_node_attributes(graph, 'pos')  # Node positions (lon, lat)
#     labels = nx.get_node_attributes(graph, 'label')  # Station labels

#     plt.figure(figsize=(15, 15))

#     # Draw nodes and edges
#     nx.draw(
#         graph, pos, with_labels=False, node_size=100, 
#         node_color="skyblue", edge_color="gray", font_size=2
#     )

#     # Highlight edges with distances
#     edge_labels = {
#         (u, v): f"{d['distance']:.2f} km"
#         for u, v, d in graph.edges(data=True) if 'distance' in d
#     }
#     nx.draw_networkx_edge_labels(graph, pos, edge_labels=edge_labels, font_size=6, label_pos=0.5)

#     # Add labels for station names
#     nx.draw_networkx_labels(graph, pos, labels=labels, font_size=8)

#     # Add a title
#     plt.title("Train Stations and Connections with Distances", fontsize=14)
#     plt.axis("off")
#     plt.show()

# # Call the visualization function
# visualize_graph(graph)

# Debug: Check for missing 'distance'
missing_distances = [
    (u, v) for u, v, data in graph.edges(data=True) if 'distance' not in data
]
if missing_distances:
    print(f"Warning: Edges missing 'distance' attribute: {missing_distances}")
else:
    print("All edges have 'distance' attribute.")


# Visualize path 
# Define source and target nodes for testing
source = "87686006"  # Replace with an actual node ID from your graph
target = "87751008"  # Replace with an actual node ID from your graph

# Debug: Check if source and target nodes exist
if source not in graph:
    print(f"Error: Source node {source} is not in the graph.")
elif target not in graph:
    print(f"Error: Target node {target} is not in the graph.")
else:
    # Debug: Check connected components
    components = list(nx.connected_components(graph))
    print(f"Number of connected components: {len(components)}")
    source_component = next((c for c in components if source in c), None)
    target_component = next((c for c in components if target in c), None)

    if source_component and target_component:
        if source_component == target_component:
            print("Source and target are in the same component.")
            # Compare algorithms
            results = compare_pathfinding_algorithms(graph, source, target)

            # Display results
            for algo, result in results.items():
                print(f"{algo}:")
                print(f"  Path: {result['path']}")
                print(f"  Time: {result['time']:.6f} seconds")
                print(f"  Cost: {result['cost']:.2f} km \n")


            # Visualize one of the paths (e.g., Dijkstra)
            # visualize_path(graph, results['Dijkstra']['path'])
        else:
            print("Source and target are in different components. No path exists.")


