#!/usr/bin/env python3
"""
Emergent Spacetime & Local Run Log Simulation (Toy Model)
Simulates a decentralized network of nodes without a global clock, demonstrating:
- Time as a local thermodynamic/computational run log
- Gravitational time dilation via information density
- Event horizon isolation & information conservation (Unitarity)
- Hawking radiation as low-bandwidth data decompression
- ER=EPR non-local shared memory across isolated nodes
"""

import random


class Node:
    def __init__(self, node_id: int, initial_data: float = 1.0):
        self.id = node_id
        self.data_density = initial_data
        self.local_time = 0.0
        self.run_log = []
        self.neighbors = []
        self.is_black_hole = False
        self.critical_density = 10.0  # Event horizon threshold
        self.hawking_emitted = 0.0
        
        # ER=EPR Shared Memory (Quantum Entanglement link)
        self.entangled_peer = None
        self.shared_state = {"parity_bit": 0, "absorbed_packets": 0}

    def connect(self, other_node: "Node"):
        """Creates a standard local spatial connection between two nodes."""
        if other_node not in self.neighbors:
            self.neighbors.append(other_node)
            other_node.neighbors.append(self)

    def entangle(self, other_node: "Node"):
        """Creates a non-local ER=EPR shared memory bridge between two nodes."""
        self.entangled_peer = other_node
        other_node.entangled_peer = self
        # Both nodes point to the exact same dictionary object in memory
        other_node.shared_state = self.shared_state

    def step(self, base_compute: float = 1.0):
        # 1. Check Event Horizon state
        if self.data_density >= self.critical_density:
            self.is_black_hole = True
        elif self.is_black_hole and self.data_density < (self.critical_density * 0.8):
            self.is_black_hole = False

        # 2. Local Run Log progression (Gravitational Time Dilation)
        time_dilation = 1.0 / (1.0 + (self.data_density * 0.2))
        dt = base_compute * time_dilation
        self.local_time += dt

        # 3. Record state in Local Run Log
        status = "BLACK_HOLE" if self.is_black_hole else "ACTIVE"
        self.run_log.append({
            "local_time": round(self.local_time, 2),
            "density": round(self.data_density, 2),
            "status": status,
            "shared_parity": self.shared_state["parity_bit"]
        })

        # 4A. BLACK HOLE REGIME: Hawking Radiation (Slow Decompression)
        if self.is_black_hole and self.neighbors:
            if random.random() < 0.15:
                target = random.choice(self.neighbors)
                hawking_packet = 0.1
                self.data_density -= hawking_packet
                target.data_density += hawking_packet
                self.hawking_emitted += hawking_packet
                # Update non-local shared state upon emission
                self.shared_state["parity_bit"] ^= 1

        # 4B. ACTIVE REGIME: Standard Spatial Information Exchange
        elif not self.is_black_hole and self.neighbors:
            escape_chance = 1.0 / (1.0 + (self.data_density ** 2) * 0.1)
            if random.random() < escape_chance:
                if random.random() < 0.85:
                    target = max(self.neighbors, key=lambda n: n.data_density)
                else:
                    target = random.choice(self.neighbors)

                packet = 0.5
                if self.data_density > packet:
                    self.data_density -= packet
                    target.data_density += packet
                    
                    # If target absorbed a packet, update its non-local shared memory
                    if target.entangled_peer:
                        target.shared_state["absorbed_packets"] += 1
                        target.shared_state["parity_bit"] ^= 1


def run_simulation(cycles: int = 30, seed: int = 42):
    random.seed(seed)  # Fixed seed for reproducible research results

    # Initialize 4 nodes in a ring topology
    nodes = [
        Node(0, initial_data=9.0),  # High-density core
        Node(1, initial_data=1.5),
        Node(2, initial_data=1.5),  # Spatially opposite to Node 0
        Node(3, initial_data=1.5)
    ]

    # Spatial connections (Ring)
    nodes[0].connect(nodes[1])
    nodes[1].connect(nodes[2])
    nodes[2].connect(nodes[3])
    nodes[3].connect(nodes[0])

    # Non-local ER=EPR Entanglement between Node 0 and Node 2
    nodes[0].entangle(nodes[2])

    initial_total_info = sum(n.data_density for n in nodes)

    for _ in range(cycles):
        for node in nodes:
            node.step()

    final_total_info = sum(n.data_density for n in nodes)

    print("=== SIMULATION SUMMARY ===")
    for n in nodes:
        print(
            f"Node {n.id} | Local Time: {n.local_time:<5.2f} | "
            f"Density: {n.data_density:<5.2f} | Black Hole: {str(n.is_black_hole):<5} | "
            f"Hawking Out: {n.hawking_emitted:<4.2f} | Shared State: {n.shared_state}"
        )

    print(f"\nInformation Conservation Check: Initial = {initial_total_info:.2f} | Final = {final_total_info:.2f}")

    print("\n=== LOCAL RUN LOG COMPARISON (Node 0 Interior vs. Node 2 Entangled Peer) ===")
    print(f"{'Cycle':<6} | {'Node 0 (Interior)':<42} | {'Node 2 (Spatially Separated Peer)'}")
    print("-" * 92)
    for i in range(min(10, cycles)):
        l0 = nodes[0].run_log[i]
        l2 = nodes[2].run_log[i]
        s0 = f"t={l0['local_time']:<5} dens={l0['density']:<5} [{l0['status']}] par={l0['shared_parity']}"
        s2 = f"t={l2['local_time']:<5} dens={l2['density']:<5} [{l2['status']}] par={l2['shared_parity']}"
        print(f"{i:<6} | {s0:<42} | {s2}")


if __name__ == "__main__":
    run_simulation()

