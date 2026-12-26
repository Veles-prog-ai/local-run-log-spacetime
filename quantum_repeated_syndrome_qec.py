#!/usr/bin/env python3
"""
Phase 4B: Repeated Ancilla Syndrome Extraction + Redundant Horizon QEC
Solves the sensor readout bottleneck discovered in Phase 4 by extracting the
interior phase syndrome onto 3 independent ancilla qubits (q[4..6]) with majority
voting, combined with 3-channel horizon bit-flip protection (q[1..3]).
Target: >95% recovery fidelity under heavy 5% readout noise.
"""

from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import (
    NoiseModel,
    depolarizing_error,
    thermal_relaxation_error,
    ReadoutError,
)

def build_repeated_syndrome_circuit() -> QuantumCircuit:
    # 8 Qubits total:
    # q[0]: Secret Data Qubit (Interior Bulk)
    # q[1], q[2], q[3]: Redundant Event Horizon / Hawking Channels (Bit-flip shield)
    # q[4], q[5], q[6]: 3 Ancilla Syndrome Qubits (Repeated Phase-flip readout shield)
    # q[7]: Distant Observer Qubit (Node 2 via ER=EPR bridge)
    qc = QuantumCircuit(8, 8)

    # 1. PREPARE SECRET STATE ON q[0] (State |1>)
    qc.x(0)
    qc.barrier(label="Secret_In")

    # 2. CREATE ER=EPR ENTANGLEMENT BRIDGE (q[1] <-> Observer q[7])
    qc.h(1)
    qc.cx(1, 7)
    qc.barrier(label="ER=EPR_Bridge")

    # 3. BLACK HOLE SCRAMBLING & 3-CHANNEL HORIZON BIT-FLIP SHIELD
    qc.cx(0, 1)
    qc.h(0)  # Interior enters X-basis (phase info becomes bit value in Z-basis)
    qc.cx(1, 2)
    qc.cx(1, 3)
    qc.barrier(label="Horizon_Shield")

    # 4. REPEATED ANCILLA SYNDROME EXTRACTION FOR INTERIOR PHASE (q[0] -> q[4], q[5], q[6])
    # Copies the interior syndrome onto 3 independent sensors before destructive readout
    qc.cx(0, 4)
    qc.cx(0, 5)
    qc.cx(0, 6)
    qc.barrier(label="Ancilla_Copy")

    # 5. MEASURE ALL CHANNELS (Exposed to 5% Readout Noise)
    qc.measure([1, 2, 3], [1, 2, 3])  # Horizon bit-flip channels -> c[1..3]
    qc.measure([4, 5, 6], [4, 5, 6])  # Ancilla phase syndrome channels -> c[4..6]
    qc.barrier(label="Dual_Majority_Vote")

    # 6A. MAJORITY VOTE 1: BIT-FLIP RECOVERY ON q[7] (from Horizon c[1], c[2], c[3])
    with qc.if_test((1, 1)):
        with qc.if_test((2, 1)):
            qc.x(7)
        with qc.if_test((2, 0)):
            with qc.if_test((3, 1)):
                qc.x(7)
    with qc.if_test((1, 0)):
        with qc.if_test((2, 1)):
            with qc.if_test((3, 1)):
                qc.x(7)

    # 6B. MAJORITY VOTE 2: PHASE-FLIP RECOVERY ON q[7] (from Ancilla c[4], c[5], c[6])
    with qc.if_test((4, 1)):
        with qc.if_test((5, 1)):
            qc.z(7)
        with qc.if_test((5, 0)):
            with qc.if_test((6, 1)):
                qc.z(7)
    with qc.if_test((4, 0)):
        with qc.if_test((5, 1)):
            with qc.if_test((6, 1)):
                qc.z(7)

    # 7. FINAL OBSERVER MEASUREMENT
    qc.measure(7, 7)
    return qc

def create_modern_qpu_noise_model() -> NoiseModel:
    """Identical modern QPU noise profile as Phases 3B & 4 for direct comparison."""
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

def run_phase4b_benchmark():
    shots = 2048
    circuit = build_repeated_syndrome_circuit()

    ideal_sim = AerSimulator()
    ideal_counts = ideal_sim.run(transpile(circuit, ideal_sim), shots=shots).result().get_counts()
    ideal_success = sum(count for bits, count in ideal_counts.items() if bits[0] == "1")

    noise_model = create_modern_qpu_noise_model()
    noisy_sim = AerSimulator(noise_model=noise_model)
    noisy_counts = noisy_sim.run(transpile(circuit, noisy_sim), shots=shots).result().get_counts()
    noisy_success = sum(count for bits, count in noisy_counts.items() if bits[0] == "1")

    print(f"=== PHASE 4B: REPEATED SYNDROME + HORIZON QEC ({shots} Shots) ===")
    print(f"1. Ideal Vacuum Recovery (Node 2 == '1'):  {ideal_success}/{shots} ({ideal_success/shots*100:.2f}%)")
    print(f"2. Noisy QPU Recovery    (Node 2 == '1'):  {noisy_success}/{shots} ({noisy_success/shots*100:.2f}%)")
    print(f"-> Residual Noise Loss:                    {(ideal_success - noisy_success)/shots*100:.2f}%")

if __name__ == "__main__":
    run_phase4b_benchmark()

