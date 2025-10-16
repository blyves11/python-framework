import networkx as nx
from pyvis.network import Network
import os

output_dir = "/Users/lenahirzel/Desktop/MSC_thesis/Parameter_documentation"  # Change this to your preferred folder
os.makedirs(output_dir, exist_ok=True)

html_file_path = os.path.join(output_dir, "parameter_graph.html")

# Define parameter details
parameters = {
    "Deposition potential": {"limits": "relative to cathodic peak: -0.4 V to -0.55 V, absolute (Autolab): -1.1 V to -1.25 V", "depends_on": ["ITO reduction","pH", "buffer"], "affects": ["Anodic peak"]},
    "ITO reduction": {"limits": "5-30 mL/min", "depends_on": ["Parameter C"], "affects": ["Parameter A", "Parameter D"]},
    "Parameter C": {"limits": "20-60 mL/min", "depends_on": ["Parameter D"], "affects": ["Parameter A"]},
    "Parameter D": {"limits": "15-45 mL/min", "depends_on": ["Parameter A"], "affects": ["Parameter B", "Parameter C"]},
}

# Create a directed graph
G = nx.DiGraph()
for param, details in parameters.items():
    for target in details["affects"]:
        G.add_edge(param, target, label=f"Affects {target}")

# Generate the interactive graph
net = Network(notebook=False, directed=True)

# Add nodes with detailed labels
for param, details in parameters.items():
    net.add_node(param, label=f"{param}\nRange: {details['limits']}")

net.from_nx(G)
net.show(html_file_path,notebook=False)