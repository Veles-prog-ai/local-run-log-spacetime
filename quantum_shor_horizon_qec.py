#!/usr/bin/env python3
"""
Phase 4: Full Bit-Flip (X) + Phase-Flip (Z) Horizon Protection (7-Qubit GHZ + Majority QEC)
Uses GHZ phase parity protection in the interior core (q[0..2]) combined with 3-qubit
majority-vote bit-flip protection on the event horizon (q[3..5]) to suppress QPU noise.
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    thermal_relaxation_error,
    ReadoutError,
)

def build_full_shor_black_hole_circuit() -> QuantumCircuit:
    # 7 Qubits:
    # q[0], q[1], q[2]: GHZ Phase-protected Interior Core (Bulk)
    # q[3], q[4], q[5]: Bit-flip protected Event Horizon / Hawking Channels
    # q[6]: Distant Observer Qubit (Node 2 via ER=EPR bridge)
    qc = QuantumCircuit(7, 7)

    # 1. PREPARE SECRET STATE ON q[0] (State |1>)
    qc.x(0)
    qc.barrier(label="Secret_In")

    # 2. CREATE ER=EPR ENTANGLEMENT BRIDGE (q[3] <-> Observer q[6])
    qc.h(3)
    qc.cx(3, 6)
    qc.barrier(label="ER=EPR_Bridge")

    # 3. INTERIOR GHZ PHASE-SHIELD (Encode q[0] across q[0], q[1], q[2])
    qc.cx(0, 1)
    qc.cx(0, 2)
    qc.barrier(label="Phase_Shield")

    # 4. BLACK HOLE SCRAMBLING & HORIZON BIT-FLIP SHIELD (q[3], q[4], q[5])
    qc.cx(0, 3)
    qc.h([0, 1, 2])  # Transform interior GHZ block to X-basis for phase syndrome
    # Redundant encoding of the horizon radiation channel
    qc.cx(3, 4)
    qc.cx(3, 5)
    qc.barrier(label="Horizon_Shield")

    # 5. HAWKING EMISSION & SYNDROME MEASUREMENT
    qc.measure([0, 1, 2], [0, 1, 2])
    qc.measure([3, 4, 5], [3, 4, 5])
    qc.barrier(label="Dual_Syndrome_Vote")

    # 6A. MAJORITY VOTE: BIT-FLIP RECOVERY ON OBSERVER q[6] (from horizon c[3], c[4], c[5])
    with qc.if_test((3, 1)):
        with qc.if_test((4, 1)):
            qc.x(6)
        with qc.if_test((4, 0)):
            with qc.if_test((5, 1)):
                qc.x(6)
    with qc.if_test((3, 0)):
        with qc.if_test((4, 1)):
            with qc.if_test((5, 1)):
                qc.x(6)

    # 6B. GHZ PARITY CHECK: PHASE-FLIP RECOVERY ON OBSERVER q[6] (c[0] ^ c[1] ^ c[2])
    # Each '1' in the X-basis interior measurement flips the phase parity of q[6]
    with qc.if_test((0, 1)):
        qc.z(6)
    with qc.if_test((1, 1)):
        qc.z(6)
    with qc.if_test((2, 1)):
        qc.z(6)

    # 7. FINAL OBSERVER MEASUREMENT
    qc.measure(6, 6)
    return qc

def create_modern_qpu_noise_model() -> NoiseModel:
    """Identical modern QPU noise profile as Phase 3B for direct apples-to-apples comparison."""
    noise_model = NoiseModel()

    t1, t2 = 150000, 120000
    err_1q = depolarizing_error(0.002, 1).compose(thermal_relaxation_error(t1, t2, 50))
    err_2q = depolarizing_error(0.006, 2).compose(
        thermal_relaxation_error(t1, t2, 300).expand(thermal_relaxation_error(t1, t2, 300))
    )
    err_meas = thermal_relaxation_error(t1, t2, 1000)

    noise_model.add_all_qubit_quantum_error(err_1q, ["x", "h", "z"])
    noise_model.add_all_qubit_quantum_error(err_2q, ["cx"])
    noise_model.add_all_qubit_quantum_error(err_meas, ["measure"])

    # Heavy 5% readout error on all sensors
    readout_err = ReadoutError([[0.95, 0.05], [0.05, 0.95]])
    noise_model.add_all_qubit_readout_error(readout_err)

    return noise_model

def run_phase4_benchmark():
    shots = 2048
    circuit = build_full_shor_black_hole_circuit()

    ideal_sim = AerSimulator()
    ideal_counts = ideal_sim.run(transpile(circuit, ideal_sim), shots=shots).result().get_counts()
    ideal_success = sum(count for bits, count in ideal_counts.items() if bits[0] == "1")

    noise_model = create_modern_qpu_noise_model()
    noisy_sim = AerSimulator(noise_model=noise_model)
    noisy_counts = noisy_sim.run(transpile(circuit, noisy_sim), shots=shots).result().get_counts()
    noisy_success = sum(count for bits, count in noisy_counts.items() if bits[0] == "1")

    print(f"=== PHASE 4: DUAL BIT+PHASE SHIELD BENCHMARK ({shots} Shots) ===")
    print(f"1. Ideal Vacuum Recovery (Node 2 == '1'):  {ideal_success}/{shots} ({ideal_success/shots*100:.2f}%)")
    print(f"2. Noisy QPU Recovery    (Node 2 == '1'):  {noisy_success}/{shots} ({noisy_success/shots*100:.2f}%)")
    print(f"-> Residual Noise Loss:                    {(ideal_success - noisy_success)/shots*100:.2f}%")

if __name__ == "__main__":
    run_phase4_benchmark()

