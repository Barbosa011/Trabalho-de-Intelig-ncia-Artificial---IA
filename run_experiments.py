import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from src.a_star import AStarSolver
from src.clustering import DeliveryClustering

# Carregar dados
graph = nx.Graph()

edges = pd.read_csv('data/grafo.csv')
for _, row in edges.iterrows():
    graph.add_edge(row['source'], row['target'], weight=row['weight'])

orders = pd.read_csv('data/pedidos.csv')

# Rodar A*
solver = AStarSolver(graph)
path, cost = solver.shortest_path('Restaurante', 'ClienteC')
print('Rota encontrada (A*):', path, 'Custo:', cost)

# Rodar K-Means
clustering = DeliveryClustering(n_clusters=2)
clustered_orders, centers = clustering.cluster_orders(orders)
print('Clusters atribuídos:', clustered_orders['cluster'].tolist())
print('Centros dos clusters:', centers)

# Plotar clusters
plt.scatter(orders['lon'], orders['lat'], c=clustered_orders['cluster'], cmap='viridis')
plt.scatter(centers[:,1], centers[:,0], c='red', marker='x')
plt.title('Agrupamento de Pedidos (K-Means)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.savefig('docs/clusters.png')
plt.close()
