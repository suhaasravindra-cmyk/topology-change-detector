class TopologyVisualizer:
    @staticmethod
    def display(graph_data):
        print("\n" + "="*30)
        print("  ADVANCED TOPOLOGY GRAPH  ")
        print("="*30)
        for node, neighbors in graph_data.items():
            connection_str = " <--> ".join([f"SW{n}" for n in neighbors])
            print(f" Switch [{node}] connects to: {connection_str if connection_str else 'None'}")
        print("="*30 + "\n")