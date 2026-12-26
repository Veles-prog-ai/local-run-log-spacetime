# Local Run Log Spacetime & Black Hole QEC (Toy Model)

An experimental Python & Qiskit research project exploring emergent spacetime, black hole information preservation, and quantum error correction through the lens of asynchronous distributed systems.

## Core Hypotheses
1. **Time as a Local Run Log:** There is no universal clock. Each node maintains its own execution log (`local_time`), which slows down proportionally to local information density (simulating gravitational time dilation).
2. **Event Horizon as Causal Isolation:** Crossing a critical density threshold isolates a node from standard spatial communication while preserving total system unitarity.
3. **Hawking Radiation & Matched Filtering:** Isolated cores leak compressed micro-packets back into the active boundary layer. An observer knowing the core's energy/Greybody signature can filter true signals out of heavy Cosmic Microwave Background (CMB) thermal noise.
4. **ER=EPR Non-Local Recovery:** Entangled parity registers (`shared_state`) allow a distant observer to heal boundary bit-flips and reconstruct scrambled quantum states across the event horizon.

---

## Project Architecture & Experimental Results

### Phase 1: Asynchronous Spacetime Network (`network_sim.py`)
Simulates a 4-node ring network without a global clock (`seed=42`, 30 cycles).
* **Time Dilation:** High-density `Node 0` progresses to `t=8.83`, while low-density boundary nodes progress to `t=26.84–27.77`.
* **Unitarity:** Total system information remains strictly conserved (`Initial = 13.50 | Final = 13.50`) across gravitational collapse and Hawking emission (`0.40` emitted).
* **ER=EPR Sync:** Spatially separated `Node 2` mirrors `Node 0`'s internal state (`absorbed_packets: 10`) behind the horizon without spatial packet routing.

### Phase 2: Black Hole QEC & CMB Noise Filtering (`qec_blackhole_sim.py`)
Simulates encoding a 12-bit payload inside an isolated core and recovering it through heavy thermal noise (`cmb_noise_level=0.75`).
* **Signal-to-Noise Filtering:** Successfully decoded `12` true Hawking packets while blocking `89` false CMB thermal noise packets.
* **ER=EPR Error Healing:** Automatically corrected `3` boundary bit-flips caused by vacuum/Unruh fluctuations, achieving **100% payload fidelity**.

### Phases 3 & 4: Qiskit Quantum Circuits & Noise Benchmarks (`2048` Shots)
Implements Hayden-Preskill / ER=EPR recovery circuits tested against depolarizing gate errors, T1/T2 thermal relaxation, and horizon readout noise:

![Quantum Recovery Benchmark](benchmark_results.png)
| Experiment File | Architecture | Gate / Readout Noise Profile | Ideal Recovery | Noisy QPU Recovery | Residual Loss |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`quantum_circuit_sim.py`** (v1) | 3-Qubit Basic ER=EPR | High gate noise (`2.5%` CX), `3%` readout | 100.00% (`2048/2048`) | **88.18%** (`1806/2048`) | 11.82% |
| **`quantum_circuit_sim.py`** (v2) | 5-Qubit Redundant Horizon | High gate noise (`2.5%` CX), `3%` readout | 100.00% (`2048/2048`) | **86.62%** (`1774/2048`) | 13.38% |
| **`quantum_threshold_qec.py`** | 5-Qubit Redundant Horizon | Modern QPU (`0.6%` CX), heavy `5%` readout | 100.00% (`2048/2048`) | **91.55%** (`1875/2048`) | 8.45% |
| **`quantum_shor_horizon_qec.py`** | 7-Qubit GHZ + Majority QEC | Modern QPU (`0.6%` CX), heavy `5%` readout | 100.00% (`2048/2048`) | **90.14%** (`1846/2048`) | 9.86% |
| **`quantum_repeated_syndrome_qec.py`** | 8-Qubit Repeated Ancilla + Horizon QEC | Modern QPU (`0.6%` CX), heavy `5%` readout | 100.00% (`2048/2048`) | **92.63%** (`1897/2048`) | **7.37%** |

> **Key Architectural Takeaways:**
> * **Quantum Threshold Theorem:** When 2-qubit gate noise is too high (`2.5%`), adding redundancy gates introduces more noise than majority voting removes (`88.18%` -> `86.62%`). Once gate errors drop below the fault-tolerance threshold (`0.6%`), the 5-qubit redundant horizon suppresses heavy `5%` boundary readout noise, boosting recovery to **91.55%**.
> * **Sensor Readout Trade-off (Phase 4):** Expanding the interior core into a 3-qubit GHZ phase-parity block (`90.14%`) reveals that single-shot GHZ parity checks amplify sensor readout noise (`5%` across 3 interior qubits), making the 5-qubit hybrid topology optimal unless repeated ancilla syndrome extraction is used.

### Phase 5: 127-Qubit IBM Brisbane Digital Twin (`run_digital_twin.py` / `run_on_real_qpu.py`)
Transpiled the 5-qubit redundant horizon circuit (`optimization_level=3`, circuit depth `30`) onto IBM's 127-qubit **`FakeBrisbane`** hardware twin using real superconducting chip coupling maps and calibration noise profiles (`2048` shots):
* **Recovered State `|1>` on Node 2:** `1980/2048` (**96.68%**)
* **Residual Hardware Loss:** **3.32%**

## Practical Applications & Benchmarking Context

Beyond its theoretical origins in black hole physics, the **5-qubit ER=EPR + Redundant Horizon** architecture functions as a **lightweight, error-mitigated quantum teleportation protocol** tailored for today's Noisy Intermediate-Scale Quantum (NISQ) hardware:

* **Modular QPU Interconnects:** Enables smaller, cost-effective quantum processors to exchange logical states across noisy physical links without requiring massive error-correction overhead.
* **Quantum Repeaters & Civil QKD Networks:** Combines pre-shared entanglement (`ER=EPR`) with majority-vote syndrome filtering to protect quantum keys against channel attenuation and sensor readout noise.
* **Lowering the Hardware Cost Barrier:** By achieving **96.68% fidelity** on a 127-qubit coupling map (`FakeBrisbane`) using only 5 qubits at circuit depth `30`, this approach demonstrates how algorithmic error mitigation can extract reliable performance from imperfect, commercially accessible hardware.

### Protocol Comparison

| Protocol / Architecture | Qubits per Logical Bit | Error Mitigation Scope | Typical Hardware Fidelity | Trade-off |
| :--- | :--- | :--- | :--- | :--- |
| **Standard Teleportation** | 3 | None (raw state transfer) | ~82% – 88% | Minimal depth, highly vulnerable to readout noise. |
| **This Model (Phase 3B / 5)** | **5** | **Channel bit-flip (`X`) + Readout noise** | **96.68%** (`FakeBrisbane`) | High fidelity with low qubit overhead (`Depth: 30`). |
| **Shor 9-Qubit Code** | 9 | Full (`X` bit-flip + `Z` phase-flip) | ~85% – 93% (NISQ) | Complete protection, but deep `CX` chains add gate noise. |
| **Surface Code** | 17 – 49+ | Full topological protection | >99.5% per cycle | Gold standard for fault-tolerant computing, high qubit cost. |

---

## Quick Start

### Phases 1 & 2 (Standard Python 3.8+)
```bash
python3 network_sim.py
python3 qec_blackhole_sim.py
```

### Phases 3 & 4 (Qiskit Simulation)
```bash
python3 -m venv venv
source venv/bin/activate
pip install qiskit qiskit-aer
python3 quantum_circuit_sim.py
python3 quantum_threshold_qec.py
python3 quantum_shor_horizon_qec.py
```

## Theoretical Background & References
This toy model translates concepts from holographic quantum gravity and quantum information theory into distributed systems simulations:
* **Bulk/Boundary QEC:** Almheiri, A., Dong, X., & Harlow, D. (2015). *Bulk Locality and Quantum Error Correction in AdS/CFT*. [arXiv:1411.7041](https://arxiv.org)
* **Black Hole Information Recovery:** Hayden, P., & Preskill, J. (2007). *Black holes as mirrors: quantum information in random subsystems*. [arXiv:0708.4025](https://arxiv.org)
* **Holographic Tensor Codes:** Pastawski, F., Yoshida, B., Harlow, D., & Preskill, J. (2015). *Holographic quantum error-correcting codes: Toy models for the bulk/boundary correspondence*. [arXiv:1503.06237](https://arxiv.org)
* **Experimental Wormhole Teleportation:** Jafferis, D., et al. (2022). *Traversable wormhole dynamics on a quantum processor*. [Nature 612, 51–55](https://nature.com)


## License
MIT License

