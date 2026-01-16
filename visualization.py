import networkx as nx
import matplotlib.pyplot as plt

def visualize_spread(G):
    if len(G.nodes) == 0:
        print("No extremist content detected. Graph not generated.")
        return

    plt.figure(figsize=(10,8))
    pos = nx.spring_layout(G)  # <-- nx is defined now
    nx.draw(G, pos, with_labels=True, node_color='red', node_size=2000, arrowsize=20)
    plt.title("Spread of Detected Extremist Content")
    plt.show()