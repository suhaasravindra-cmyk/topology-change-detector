from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib.packet import packet, ethernet
from ryu.topology import event

# Import your custom modules
from topology_mapper import TopologyMapper
from topology_visualizer import TopologyVisualizer
from topology_logger import TopologyLogger

class MyDetector(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    def __init__(self, *args, **kwargs):
        super(MyDetector, self).__init__(*args, **kwargs)
        self.mac_to_port = {}
        # Initialize helpers
        self.mapper = TopologyMapper(self)
        self.visualizer = TopologyVisualizer()
        self.logger_tool = TopologyLogger()

    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        datapath = ev.msg.datapath
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        match = parser.OFPMatch()
        actions = [parser.OFPActionOutput(ofproto.OFPP_CONTROLLER, ofproto.OFPCML_NO_BUFFER)]
        inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]
        mod = parser.OFPFlowMod(datapath=datapath, priority=0, match=match, instructions=inst)
        datapath.send_msg(mod)
        self.logger_tool.log_event("SWITCH_JOIN", f"Switch {datapath.id} connected")

    @set_ev_cls(ofp_event.EventOFPPacketIn, MAIN_DISPATCHER)
    def _packet_in_handler(self, ev):
        msg = ev.msg
        datapath = msg.datapath
        ofproto = datapath.ofproto
        parser = datapath.ofproto_parser
        in_port = msg.match['in_port']
        pkt = packet.Packet(msg.data)
        eth = pkt.get_protocols(ethernet.ethernet)[0]
        dst, src, dpid = eth.dst, eth.src, datapath.id
        
        self.mac_to_port.setdefault(dpid, {})
        self.mac_to_port[dpid][src] = in_port
        out_port = self.mac_to_port[dpid].get(dst, ofproto.OFPP_FLOOD)
        
        # LOGGING PACKET-IN (Requirement: Controller behavior observation)
        if out_port == ofproto.OFPP_FLOOD:
            self.logger_tool.log_event("FLOODING", f"Switch {dpid} flooding for {dst}")
        
        actions = [parser.OFPActionOutput(out_port)]
        data = None if msg.buffer_id != ofproto.OFP_NO_BUFFER else msg.data
        out = parser.OFPPacketOut(datapath=datapath, buffer_id=msg.buffer_id, 
                                  in_port=in_port, actions=actions, data=data)
        datapath.send_msg(out)

    # MONITOR LINK DELETE (Requirement: Monitor link events)
    @set_ev_cls(event.EventLinkDelete)
    def link_del_handler(self, ev):
        detail = f"Link between {ev.link.src.dpid} and {ev.link.dst.dpid} removed"
        self.logger_tool.log_event("LINK_FAILURE", detail)
        self.visualizer.display_alert(detail)
        # Update and Display Map
        new_map = self.mapper.update_map()
        self.visualizer.display_graph(new_map)