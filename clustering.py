import pandas as pd
from sklearn.cluster import KMeans

class DeliveryClustering:
    def __init__(self, n_clusters=2):
        self.n_clusters = n_clusters

    def cluster_orders(self, orders):
        coords = orders[['lat', 'lon']]
        kmeans = KMeans(n_clusters=self.n_clusters, random_state=42).fit(coords)
        orders['cluster'] = kmeans.labels_
        return orders, kmeans.cluster_centers_
