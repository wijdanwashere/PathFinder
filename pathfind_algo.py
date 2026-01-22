import time
import networkx as nx

def compare_pathfinding_algorithms(graph, source, target):
    """Compare pathfinding algorithms on the graph using PK-based distances."""
    results = {}

    # Shortest Path (Unweighted)
    start_time = time.time()
    sp_path = nx.shortest_path(graph, source=source, target=target)
    sp_time = time.time() - start_time
    results['Shortest Path (Unweighted)'] = {
        'path': sp_path,
        'time': sp_time,
        'cost': len(sp_path) - 1  # Number of edges
    }

    # Dijkstra Path (Weighted)
    start_time = time.time()
    dijkstra_path = nx.dijkstra_path(graph, source=source, target=target, weight='distance')
    dijkstra_time = time.time() - start_time
    dijkstra_cost = sum(graph[u][v]['distance'] for u, v in zip(dijkstra_path[:-1], dijkstra_path[1:]))
    results['Dijkstra'] = {
        'path': dijkstra_path,
        'time': dijkstra_time,
        'cost': dijkstra_cost
    }
    

    # A* Path (Heuristic)
    def heuristic(node1, node2):
        """PK-based heuristic function for A*."""
        pk1 = graph.nodes[node1].get('pk')
        pk2 = graph.nodes[node2].get('pk')
        if pk1 is not None and pk2 is not None:
            return abs(pk2 - pk1)  # Absolute PK difference as heuristic
        else:
            return float('inf')  # Fallback for missing PKs

    start_time = time.time()
    astar_path = nx.astar_path(graph, source=source, target=target, heuristic=heuristic, weight='distance')
    astar_time = time.time() - start_time
    astar_cost = sum(graph[u][v]['distance'] for u, v in zip(astar_path[:-1], astar_path[1:]))
    results['A*'] = {
        'path': astar_path,
        'time': astar_time,
        'cost': astar_cost
    }

    return results
