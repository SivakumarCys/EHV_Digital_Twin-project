import networkx as nx


def simulate_fault_propagation(source_fault_node):
    G = nx.Graph()

    # 1. Define Topology
    # Structure: Transformer -> Bus -> Breaker -> Outbound
    edges = [
        ('Main_Transformer', 'Primary_Bus'),
        ('Primary_Bus', 'Breaker_1'),
        ('Primary_Bus', 'Breaker_2'),
        ('Breaker_1', 'Feeder_A'),
        ('Breaker_2', 'Feeder_B')
    ]
    G.add_edges_from(edges)

    # 2. Define Propagation Logic
    # We use a Shortest Path length to determine 'Risk Level'
    # Closer nodes to the fault have higher risk scores.

    print(f"--- SIMULATING FAULT AT: {source_fault_node} ---")

    try:
        # Calculate distance from the fault to all other nodes
        lengths = nx.single_source_shortest_path_length(G, source_fault_node)

        for node, distance in lengths.items():
            if distance == 0:
                status = "🔴 SOURCE OF FAULT"
            elif distance == 1:
                status = "🟠 CRITICAL RISK (Direct Connection)"
            elif distance == 2:
                status = "🟡 MONITORING (Secondary Connection)"
            else:
                status = "🟢 STABLE"

            print(f"Node: {node:16} | Hop Distance: {distance} | Status: {status}")

    except nx.NodeNotFound:
        print(f"Node {source_fault_node} not found in the substation topology.")


# Run the simulation on the Main Transformer
simulate_fault_propagation('Main_Transformer')