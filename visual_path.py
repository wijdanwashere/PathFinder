import networkx as nx
import matplotlib.pyplot as plt

def visualize_path(graph, path):
    """Visualize the graph with a highlighted path."""
    pos = nx.get_node_attributes(graph, 'pos')

    plt.figure(figsize=(15, 15))

    # Draw nodes and edges
    nx.draw(
        graph, pos, with_labels=False, node_size=50, 
        node_color="skyblue", edge_color="gray"
    )

    # Highlight the path
    path_edges = list(zip(path[:-1], path[1:]))
    nx.draw_networkx_edges(graph, pos, edgelist=path_edges, edge_color="red", width=3)

    # Add labels
    node_labels = nx.get_node_attributes(graph, 'label')
    nx.draw_networkx_labels(graph, pos, labels=node_labels, font_size=8)

    plt.title("Highlighted Path", fontsize=14)
    plt.axis("off")
    plt.show()
