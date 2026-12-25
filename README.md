# Local Run Log Spacetime & Black Hole QEC (Toy Model)

An experimental Python & Qiskit research project exploring emergent spacetime, black hole information preservation, and quantum error correction through the lens of asynchronous distributed systems.

## Core Hypotheses
1. **Time as a Local Run Log:** There is no universal clock. Each node maintains its own execution log (`local_time`), which slows down proportionally to local information density (simulating gravitational time dilation).
2. **Event Horizon as Causal Isolation:** Crossing a critical density threshold isolates a node from standard spatial communication while preserving total system unitarity.
3. **Hawking Radiation & Matched Filtering:** Isolated cores leak compressed micro-packets back into the active boundary layer. An observer knowing the core's energy/Greybody signature can filter true signals out of heavy Cosmic Microwave Background (CMB) thermal noise.
4. **ER=EPR Non-Local Recovery:** Entangled parity registers (`shared_state`) allow a distant observer to heal boundary bit-flips and reconstruct scrambled quantum states across the event horizon.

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

### Phase 3: Qiskit Quantum Circuit & Realistic QPU Noise (`quantum_circuit_sim.py`)
Implements a 3-qubit Hayden-Preskill / ER=EPR recovery protocol benchmarked over `2048` shots against depolarizing gate errors, T1/T2 thermal relaxation, and 3% readout noise.
* **Ideal Vacuum Recovery:** `2048/2048` (**100.00%**)
* **Noisy QPU Recovery:** `1806/2048` (**88.18%**, `11.82%` thermal/gate decoherence loss)

## Quick Start

### Phases 1 & 2 (Standard Python 3.8+)
```bash
python3 network_sim.py
python3 qec_blackhole_sim.py
```

### Phase 3 (Qiskit Simulation)
```bash
python3 -m venv venv
source venv/bin/activate
pip install qiskit qiskit-aer
python3 quantum_circuit_sim.py
```

## License
MIT License

