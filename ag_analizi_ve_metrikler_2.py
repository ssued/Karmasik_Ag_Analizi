import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import networkx.algorithms.community as nx_comm

# Dosyaları oku
df_teams = pd.read_csv('mlb_teams.csv')
df_games = pd.read_csv('mlb_games.csv')

isimler = dict(zip(df_teams['prefix_1'], df_teams['team']))

# Kenarları oluştur
edges = df_games[['away_team', 'home_team']].drop_duplicates()

# 4. Yönsüz Ağ (G)
plt.figure(figsize=(10, 5))
G = nx.from_pandas_edgelist(edges, 'away_team', 'home_team')
nx.set_node_attributes(G, isimler, 'label') # İsimleri ekle

plt.subplot(1, 2, 1)
# Düğümleri yerleştir ve çiz
pos = nx.spring_layout(G, seed=42)
nx.draw(G, pos, node_size=100, node_color='skyblue', with_labels=True, font_size=7)
plt.title("Yönsüz Ağ (G)")

# 5. Yönlü Ağ (G_directed)
G_directed = nx.from_pandas_edgelist(edges, 'away_team', 'home_team', create_using=nx.DiGraph())

plt.subplot(1, 2, 2)
nx.draw(G_directed, pos, node_size=100, node_color='lightgreen', with_labels=True, font_size=7, arrowsize=8)
plt.title("Yönlü Ağ (G_directed)")
plt.show()

# 6-7. Dereceler ve Ortalama
dereceler = dict(G.degree())
ort_derece = sum(dereceler.values()) / len(G)
print(f"Düğüm Sayısı: {len(G)}")
print(f"Ortalama Derece: {ort_derece:.2f}")

# 8. Histogram
plt.figure(figsize=(6, 4))
plt.hist(dereceler.values(), bins=20, color='orange', edgecolor='black')
plt.title("Derece Dağılımı")
plt.show()

# 9-14. Merkezilik Hesapları (Listeler ve en iyileri yazdırır)
deg_c = nx.degree_centrality(G)
close_c = nx.closeness_centrality(G)
bet_c = nx.betweenness_centrality(G)
eig_c = nx.eigenvector_centrality(G, max_iter=1000)
katz_c = nx.katz_centrality(G, alpha=0.01)
pg_rank = nx.pagerank(G)

# 15. Modularity (Topluluk Yapısı)
topluluklar = list(nx_comm.greedy_modularity_communities(G))
modularity = nx_comm.modularity(G, topluluklar)
print(f"\nModularity: {modularity:.4f}")

# 16-18. Diğer Metrikler
density = nx.density(G)
cluster = nx.average_clustering(G)
if nx.is_connected(G):
    cap = nx.diameter(G)
else:
    # Bağlı değilse en büyük parçanın çapını al
    buyuk_parca = G.subgraph(max(nx.connected_components(G), key=len))
    cap = nx.diameter(buyuk_parca)

print(f"Density: {density:.4f}")
print(f"Clustering: {cluster:.4f}")
print(f"Diameter: {cap}")

# 19. Derece Dağılımı Çizimi
sirali_derece = sorted([d for n, d in G.degree()], reverse=True)
plt.plot(sirali_derece)
plt.xscale('log')
plt.yscale('log')
plt.title("Derece Dağılımı (Log-Log)")
plt.show()
