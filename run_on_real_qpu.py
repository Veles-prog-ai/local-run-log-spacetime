#!/usr/bin/env python3
"""
Phase 5: Live Execution on Real IBM Quantum Superconducting Hardware (QPU)
Deploys the 5-qubit ER=EPR + Redundant Horizon circuit onto a live physical QPU
using Qiskit Runtime SamplerV2.
"""

import os
from qiskit import QuantumCircuit
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler

def build_hardware_ready_circuit() -> QuantumCircuit:
    # 5-Qubit Redundant Horizon Circuit (Phase 3B optimal hardware topology)
    qc = QuantumCircuit(5, 5)

    # 1. Encode Secret State |1> on Interior Qubit q[0]
    qc.x(0)
    qc.barrier()

    # 2. ER=EPR Entanglement Bridge (q[1] <-> Observer q[4])
    qc.h(1)
    qc.cx(1, 4)
    qc.barrier()

    # 3. Scrambling & 3-Channel Horizon Redundancy
    qc.cx(0, 1)
    qc.h(0)
    qc.cx(1, 2)
    qc.cx(1, 3)
    qc.barrier()

    # 4. Measure Horizon & Interior
    qc.measure([0, 1, 2, 3], [0, 1, 2, 3])
    qc.barrier()

    # 5. Dynamic Feed-Forward Recovery on Observer q[4]
    with qc.if_test((1, 1)):
        with qc.if_test((2, 1)):
            qc.x(4)
        with qc.if_test((2, 0)):
            with qc.if_test((3, 1)):
                qc.x(4)
    with qc.if_test((1, 0)):
        with qc.if_test((2, 1)):
            with qc.if_test((3, 1)):
                qc.x(4)

    with qc.if_test((0, 1)):
        qc.z(4)

    qc.measure(4, 4)
    return qc

def execute_on_live_qpu():
    token = os.getenv("IBM_QUANTUM_TOKEN", "TVOJ_IBM_API_TOKEN")
    if token == "TVOJ_IBM_API_TOKEN":
        print("Set your IBM_QUANTUM_TOKEN environment variable or paste your token first.")
        return

    # Connect to IBM Quantum Cloud and automatically pick the least busy real QPU
    service = QiskitRuntimeService(channel="ibm_quantum", token=token)
    backend = service.least_busy(operational=True, simulator=False, min_num_qubits=5)
    print(f"Connected to Live QPU: {backend.name} ({backend.num_qubits} qubits)")

    # Transpile circuit to match the physical chip's native gates and qubit layout
    qc = build_hardware_ready_circuit()
    pm = generate_preset_pass_manager(backend=backend, optimization_level=3)
    isa_circuit = pm.run(qc)

    # Submit job to the real quantum processor (1024 shots)
    shots = 1024
    sampler = Sampler(mode=backend)
    job = sampler.run([isa_circuit], shots=shots)
    print(f"Job submitted! Job ID: {job.job_id()} (Waiting in QPU queue...)")

    result = job.result()
    counts = result[0].data.c.get_counts()

    recovered = sum(count for bits, count in counts.items() if bits[0] == "1")
    print(f"\n=== LIVE HARDWARE RESULTS ({backend.name}) ===")
    print(f"Recovered State |1> on Node 2: {recovered}/{shots} ({recovered/shots*100:.2f}%)")

if __name__ == "__main__":
    execute_on_live_qpu()#!/usr/bin/env python3
"""
Phase 5 (Local Digital Twin): Benchmarking on IBM's 127-Qubit FakeBrisbane Twin
Runs the 5-qubit ER=EPR circuit using real calibration data, qubit coupling maps,
and hardware noise profiles from IBM's Brisbane superconducting processor—no cloud account required.
"""

from qiskit import transpile
from qiskit_ibm_runtime.fake_provider import FakeBrisbane
from run_on_real_qpu import build_hardware_ready_circuit

def run_digital_twin_benchmark():
    # Load the exact 127-qubit coupling map & hardware calibration of IBM Brisbane
    backend = FakeBrisbane()
    qc = build_hardware_ready_circuit()

    # Transpile circuit to fit the physical chip's topology (SWAP routing + native gates)
    isa_circuit = transpile(qc, backend=backend, optimization_level=3)
    print(f"Transpiled onto {backend.name} ({backend.num_qubits} qubits) | Depth: {isa_circuit.depth()}")

    shots = 2048
    job = backend.run(isa_circuit, shots=shots)
    counts = job.result().get_counts()

    recovered = sum(count for bits, count in counts.items() if bits[0] == "1")
    print(f"=== IBM BRISBANE DIGITAL TWIN RESULTS ({shots} Shots) ===")
    print(f"Recovered State |1> on Node 2: {recovered}/{shots} ({recovered/shots*100:.2f}%)")

if __name__ == "__main__":
    run_digital_twin_benchmark()


