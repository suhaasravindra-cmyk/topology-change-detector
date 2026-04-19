# SDN Mininet Project - Orange Problem

## Problem Statement
This project implements a Software-Defined Networking (SDN) solution using a Ryu controller and Mininet topology. The goal is to demonstrate:
- Controller-switch interaction  
- Flow rule design using OpenFlow  
- Network behavior observation  
- Functional and performance testing  

---

# System Requirements
- Ubuntu (WSL2 / Native)
- Python 3.x
- Ryu Controller
- Mininet
- Open vSwitch
- OpenFlow 1.3

---

# Setup and Execution (All 4 Steps)

## Step 1: Open Project Folder
```bash
cd ~/sdn_project
code .
```

## Step 2: Activate Virtual Environment
```bash
source venv/bin/activate
```
You should see `(venv)`

## Step 3: Start Ryu Controller
```bash
ryu-manager topology_detector.py
```
Keep this terminal running.

## Step 4: Start Mininet (Open Second Terminal)
```bash
cd ~/sdn_project
source venv/bin/activate
sudo mn --controller=remote,ip=127.0.0.1 --mac --switch=ovs,protocols=OpenFlow13 --topo=single,3
```

---

# Controller Logic
The file `topology_detector.py` performs:
- **Packet-In Handling**: When a switch has no matching flow rule, it sends packet info to the controller.
- **MAC Learning**: The controller learns source MAC addresses and remembers switch ports.
- **Match-Action Rules**: The controller installs forwarding rules based on destination MAC.
- **Flow Optimization**: Once installed, packets are forwarded directly by the switch.

---

# Functional Testing

## Scenario 1: Normal Forwarding
Inside Mininet:
```bash
pingall
```
**Expected Result**: All hosts communicate successfully with 0% packet loss

## Scenario 2: Link Failure
Inside Mininet:
```bash
link s1 h3 down
h1 ping h3
```
**Expected Result**: h1 cannot reach h3 with 100% packet loss

---

# Performance Testing

## Latency Test
```bash
h1 ping h2
```
Check RTT values.

## Throughput Test
```bash
h1 iperf h2
```
Check bandwidth speed.

---

# Flow Table Verification
Run in Ubuntu terminal:
```bash
sudo ovs-ofctl dump-flows s1
```

---

# Required Screenshots
Take screenshots of:
1. `pingall` 
2. `link s1 h3 down` 
3. `iperf` 
4. `dump-flows`

# SDN Topology Discovery and Monitoring

## 1. Network Topology Setup
The network consists of a linear topology with 2 switches and 2 hosts connected to a remote Ryu controller.

![Mininet Setup](images/environment_setup.png)

## 2. Event Monitoring & Logging
The controller monitors the network for `SWITCH_JOIN` and `FLOODING` events. These are logged in real-time to `network_audit.log`.

![Network Events](images/ryu_events.png)

## 3. Topology Mapping & Logic
The `TopologyMapper` class maintains an adjacency list. Once a ping is initiated, the controller installs specific flow rules.

![Flow Table Rules](images/flow_table.png)

## 4. Performance Metrics
Connectivity was verified via `pingall` and bandwidth was measured using `iperf`.

![Performance Results](images/iperf.png)