#!/usr/bin/env python3
"""
Phase 3: Quantum Circuit Implementation with Realistic Hardware Noise Model
Compares ideal ER=EPR black hole information recovery against a noisy QPU environment
(simulating thermal decoherence, gate depolarizing errors, and readout noise).
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    thermal_relaxation_error,
    ReadoutError,
)

def build_black_hole_qec_circuit() -> QuantumCircuit:
    qc = QuantumCircuit(3, 3)

    # 1. PREPARE SECRET STATE ON q[0] (State |1>)
    qc.x(0)
    qc.barrier(label="Secret_In")

    # 2. CREATE ER=EPR ENTANGLEMENT BRIDGE (Horizon q[1] <-> Observer q[2])
    qc.h(1)
    qc.cx(1, 2)
    qc.barrier(label="ER=EPR_Bridge")

    # 3. BLACK HOLE SCRAMBLING (Secret q[0] interacts with Horizon q[1])
    qc.cx(0, 1)
    qc.h(0)
    qc.barrier(label="Scrambling")

    # 4. HAWKING EMISSION MEASUREMENT
    qc.measure([0, 1], [0, 1])
    qc.barrier(label="ER=EPR_Recovery")

    # 5. OBSERVER (NODE 2) RECONSTRUCTS DATA ON q[2]
    with qc.if_test((1, 1)):
        qc.x(2)
    with qc.if_test((0, 1)):
        qc.z(2)

    qc.measure(2, 2)
    return qc

def create_realistic_qpu_noise_model() -> NoiseModel:
    """Builds a realistic superconducting QPU noise profile (CMB / Thermal equivalent)."""
    noise_model = NoiseModel()

    # 1. Gate errors (Depolarizing noise: 1% on 1-qubit gates, 2.5% on 2-qubit CX gates)
    error_1q = depolarizing_error(0.01, 1)
    error_2q = depolarizing_error(0.025, 2)
    noise_model.add_all_qubit_quantum_error(error_1q, ["x", "h", "z"])
    noise_model.add_all_qubit_quantum_error(error_2q, ["cx"])

    # 2. Thermal relaxation (T1/T2 decoherence times in nanoseconds)
    t1, t2 = 50000, 70000  # 50us / 70us realistic hardware coherence
    time_1q, time_2q, time_meas = 50, 300, 1000
    relax_1q = thermal_relaxation_error(t1, t2, time_1q)
    relax_2q = thermal_relaxation_error(t1, t2, time_2q).expand(
        thermal_relaxation_error(t1, t2, time_2q)
    )
    relax_meas = thermal_relaxation_error(t1, t2, time_meas)

    noise_model.add_all_qubit_quantum_error(relax_1q, ["x", "h", "z"])
    noise_model.add_all_qubit_quantum_error(relax_2q, ["cx"])
    noise_model.add_all_qubit_quantum_error(relax_meas, ["measure"])

    # 3. Readout error (3% chance of misreading Hawking radiation at the horizon)
    readout_err = ReadoutError([[0.97, 0.03], [0.03, 0.97]])
    noise_model.add_all_qubit_readout_error(readout_err)

    return noise_model

def run_comparison():
    shots = 2048
    circuit = build_black_hole_qec_circuit()

    # --- RUN 1: IDEAL VACUUM ---
    ideal_sim = AerSimulator()
    ideal_counts = ideal_sim.run(transpile(circuit, ideal_sim), shots=shots).result().get_counts()
    ideal_success = sum(count for bits, count in ideal_counts.items() if bits[0] == "1")

    # --- RUN 2: NOISY QPU (REALISTIC THERMAL + GATE + READOUT NOISE) ---
    noise_model = create_realistic_qpu_noise_model()
    noisy_sim = AerSimulator(noise_model=noise_model)
    noisy_counts = noisy_sim.run(transpile(circuit, noisy_sim), shots=shots).result().get_counts()
    noisy_success = sum(count for bits, count in noisy_counts.items() if bits[0] == "1")

    print(f"=== QUANTUM FIDELITY BENCHMARK ({shots} Shots) ===")
    print(f"1. Ideal Vacuum Recovery (Node 2 == '1'):  {ideal_success}/{shots} ({ideal_success/shots*100:.2f}%)")
    print(f"2. Noisy QPU Recovery    (Node 2 == '1'):  {noisy_success}/{shots} ({noisy_success/shots*100:.2f}%)")
    print(f"-> Information Loss Induced by Noise:      {(ideal_success - noisy_success)/shots*100:.2f}%")

if __name__ == "__main__":
    run_comparison()

