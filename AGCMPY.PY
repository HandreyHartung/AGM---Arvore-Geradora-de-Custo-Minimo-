import networkx as nx
import matplotlib.pyplot as plt

pontos = ['Servidor', 'PC_A', 'PC_B', 'PC_C', 'PC_D', 'Impressora']

opcoes_de_cabo = [
    ('Servidor', 'PC_A', 15),
    ('Servidor', 'PC_B', 12),
    ('PC_A', 'PC_C', 5),
    ('PC_A', 'PC_D', 18),
    ('PC_B', 'PC_C', 8),
    ('PC_B', 'Impressora', 25),
    ('PC_C', 'PC_D', 10),
    ('PC_D', 'Impressora', 4),
    ('PC_A', 'PC_B', 14),
    ('PC_C', 'Impressora', 22)
]

G_original = nx.Graph()
G_original.add_weighted_edges_from(opcoes_de_cabo)

pos = nx.spring_layout(G_original, seed=42)

custo_bruto = sum(data['weight'] for _, _, data in G_original.edges(data=True))

G_agm = nx.minimum_spanning_tree(G_original)

custo_otimizado = G_agm.size(weight='weight')
economia = custo_bruto - custo_otimizado

fig, axes = plt.subplots(1, 2, figsize=(15, 7))
fig.suptitle(
    "Otimização de Cabeamento de Rede Usando a Árvore Geradora de Custo Mínimo (AGM)",
    fontsize=16, y=1.02
)

ax1 = axes[0]
ax1.set_title(f"1. Rede Original (Todas as Opções)\nCusto Total: {custo_bruto} metros", color='darkred')

nx.draw_networkx_nodes(G_original, pos, node_color='#FFDDDD', node_size=1200, ax=ax1, edgecolors='darkred')
nx.draw_networkx_labels(G_original, pos, font_weight='bold', ax=ax1)

edges_labels = nx.get_edge_attributes(G_original, 'weight')
nx.draw_networkx_edges(G_original, pos, edge_color='gray', style='dashed', width=1.0, ax=ax1)
nx.draw_networkx_edge_labels(G_original, pos, edge_labels=edges_labels, font_color='gray', ax=ax1)


ax2 = axes[1]
ax2.set_title(f"2. Rede Otimizada (AGM)\nCusto Final: {custo_otimizado} metros (Economia de {economia}m)", color='darkgreen')

nx.draw_networkx_nodes(G_agm, pos, node_color='#DDFFDD', node_size=1200, ax=ax2, edgecolors='darkgreen')
nx.draw_networkx_labels(G_agm, pos, font_weight='bold', ax=ax2)

agm_edges_labels = nx.get_edge_attributes(G_agm, 'weight')
nx.draw_networkx_edges(G_agm, pos, edge_color='darkgreen', width=3.0, ax=ax2)
nx.draw_networkx_edge_labels(G_agm, pos, edge_labels=agm_edges_labels, font_color='darkgreen', ax=ax2, font_weight='bold')

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.show()