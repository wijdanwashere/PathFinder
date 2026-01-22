import networkx as nx
from distance_calcutor import haversine
from geo_utils import extract_coordinates, pk_to_km
from math import isclose, radians, sin, cos, sqrt, atan2


def build_graph(data):
    """Build a graph from the processed data."""
    graph = nx.Graph()

    # Add nodes with attributes
    for _, row in data.iterrows():
        lon, lat = extract_coordinates(row['Geo Shape'])
        graph.add_node(
            row['CODE_UIC'], 
            label=row['LIBELLE'], 
            pos=(lon, lat),
            pk=pk_to_km(row['PK']),
            commune=row['COMMUNE']
        )

    # Add edges based on CODE_LIGNE
    # Add edges based on CODE_LIGNE
    for code_ligne, group in data.groupby('CODE_LIGNE'):
        stations = group['CODE_UIC'].tolist()
        for i in range(len(stations) - 1):
            node1, node2 = stations[i], stations[i + 1]

            # Calculate distance based on PK
            pk1 = graph.nodes[node1].get('pk')
            pk2 = graph.nodes[node2].get('pk')
            if pk1 is not None and pk2 is not None and not isclose(pk1, pk2):
                distance = abs(pk2 - pk1)  # Absolute difference in kilometers
            else:
                distance = 0  # Fallback for invalid PKs

            # Add edge with distance attribute
            graph.add_edge(node1, node2, distance=distance)

    return graph