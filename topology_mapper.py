from ryu.topology.api import get_switch, get_link

class TopologyMapper:
    def __init__(self, ryu_app):
        self.ryu_app = ryu_app
        self.graph = {} # The Topology Map (Adjacency List)

    def update_map(self):
        switches = get_switch(self.ryu_app, None)
        links = get_link(self.ryu_app, None)
        
        # Build a graph structure for the map
        self.graph = {s.dp.id: [] for s in switches}
        for link in links:
            self.graph[link.src.dpid].append(link.dst.dpid)
        return self.graph