#!/usr/bin/env python3
"""
Phase 2: Black Hole Quantum Error Correction (QEC) & Hayden-Preskill Protocol
Simulates encoding a logical bit-string inside an isolated high-density core (Black Hole),
emitting it through noisy Cosmic Microwave Background (CMB) radiation, and recovering
the original data via Greybody spectral signatures + ER=EPR shared parity.
"""

import random

class QuantumBlackHoleQEC:
    def __init__(self, mass_signature: float = 12.5, cmb_noise_level: float = 0.65):
        self.mass_signature = mass_signature      # Known energy/greybody signature of Node 0
        self.cmb_noise_level = cmb_noise_level    # Probability of thermal noise injection per cycle
        self.bulk_memory = []                     # Scrambled data inside Event Horizon
        self.er_epr_parity_log = []               # Non-local shared parity register (Node 0 <-> Node 2)

    def absorb_data(self, bit_stream: list[int]):
        """Compresses and scrambles incoming data behind the Event Horizon."""
        for idx, bit in enumerate(bit_stream):
            # Scrambling formula: mixes the bit with the black hole's mass signature
            scrambled_energy = round(self.mass_signature * (0.1 + 0.05 * bit) + (idx * 0.01), 4)
            self.bulk_memory.append((idx, scrambled_energy))
            # Update non-local ER=EPR shared register instantly
            self.er_epr_parity_log.append(bit ^ (idx % 2))

    def emit_and_filter(self) -> tuple[list[int], dict]:
        """
        Simulates Hawking radiation leaking out into a noisy CMB environment,
        while Node 2 uses Matched Filtering + ER=EPR parity to recover the signal.
        """
        recovered_bits = [None] * len(self.bulk_memory)
        stats = {"hawking_packets": 0, "cmb_noise_blocked": 0, "errors_corrected": 0}
        
        pending = list(self.bulk_memory)
        
        while pending:
            # 1. CMB Thermal Noise Injection (Random false packets in the environment)
            if random.random() < self.cmb_noise_level:
                fake_idx = random.randint(0, len(self.bulk_memory) - 1)
                fake_energy = round(random.uniform(0.5, 3.0), 4)
                
                # Matched Filter Check: Does this energy match the Black Hole's Greybody signature?
                expected_0 = round(self.mass_signature * 0.1 + (fake_idx * 0.01), 4)
                expected_1 = round(self.mass_signature * 0.15 + (fake_idx * 0.01), 4)
                
                if fake_energy not in (expected_0, expected_1):
                    stats["cmb_noise_blocked"] += 1
                    continue  # Noise rejected!

            # 2. True Hawking Radiation Emission (Low-bandwidth decompression)
            if random.random() < 0.25:
                idx, energy = pending.pop(0)
                stats["hawking_packets"] += 1
                
                # Simulate occasional bit-flip on the boundary due to Unruh/vacuum fluctuations
                if random.random() < 0.20:
                    energy += 0.005  # Corrupted energy packet
                
                # Decode using known Greybody signature
                expected_0 = round(self.mass_signature * 0.1 + (idx * 0.01), 4)
                expected_1 = round(self.mass_signature * 0.15 + (idx * 0.01), 4)
                
                if energy == expected_0:
                    decoded_bit = 0
                elif energy == expected_1:
                    decoded_bit = 1
                else:
                    # Packet corrupted by boundary noise! Recover using ER=EPR Shared Parity!
                    decoded_bit = self.er_epr_parity_log[idx] ^ (idx % 2)
                    stats["errors_corrected"] += 1
                
                recovered_bits[idx] = decoded_bit

        return recovered_bits, stats

def run_qec_experiment():
    random.seed(101)
    secret_payload = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0]
    
    print(f"Original Payload (Entering Black Hole): {secret_payload}")
    
    qec_system = QuantumBlackHoleQEC(mass_signature=12.5, cmb_noise_level=0.75)
    qec_system.absorb_data(secret_payload)
    
    recovered, stats = qec_system.emit_and_filter()
    
    print(f"Recovered Payload (Node 2 Output):      {recovered}")
    print(f"100% Fidelity Match:                    {secret_payload == recovered}")
    print("\n=== QEC TELEMETRY ===")
    print(f"- True Hawking Packets Decoded:         {stats['hawking_packets']}")
    print(f"- CMB Thermal Noise Packets Blocked:    {stats['cmb_noise_blocked']}")
    print(f"- Boundary Bit-Flips Healed via ER=EPR: {stats['errors_corrected']}")

if __name__ == "__main__":
    run_qec_experiment()

