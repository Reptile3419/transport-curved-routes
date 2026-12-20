class TransportNetwork:
    """Представление транспортной сети."""

    def __init__(self):
        self.nodes = []
        self.edges = []

    def add_node(self, node):
        self.nodes.append(node)

    def add_edge(self, start, end, distance):
        self.edges.append((start, end, distance))
