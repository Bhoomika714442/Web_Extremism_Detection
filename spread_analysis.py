import networkx as nx
import random

def analyze_spread(data):
    extremist_data = data[data['prediction'] == "Extremist"]
    G = nx.DiGraph()
    users = [f"User{i}" for i in range(len(extremist_data))]

    for i, user in enumerate(users):
        # Randomly connect to 1–3 other users ahead
        targets = random.sample(users[i+1:], k=min(3, len(users)-i-1))
        for t in targets:
            G.add_edge(user, t)
    return G