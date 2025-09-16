import heapq
import networkx as nx

class AStarSolver:
    def __init__(self, graph):
        self.graph = graph

    def heuristic(self, u, v):
        return abs(hash(u) - hash(v)) % 10

    def shortest_path(self, start, goal):
        queue = [(0, start, [])]
        visited = set()
        while queue:
            (cost, node, path) = heapq.heappop(queue)
            if node in visited:
                continue
            visited.add(node)
            path = path + [node]
            if node == goal:
                return path, cost
            for neighbor in self.graph.neighbors(node):
                weight = self.graph[node][neighbor]['weight']
                heapq.heappush(queue, (cost + weight + self.heuristic(neighbor, goal), neighbor, path))
        return None, float('inf')
