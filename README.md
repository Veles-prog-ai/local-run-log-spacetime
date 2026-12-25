# Local Run Log Spacetime (Toy Model)

An experimental Python simulation exploring emergent spacetime, black hole information preservation, and quantum entanglement through the lens of asynchronous distributed systems.

## Core Hypotheses
1. **Time as a Local Run Log:** There is no universal clock. Each node maintains its own execution log (`local_time`), which slows down proportionally to local information density (simulating gravitational time dilation).
2. **Event Horizon as Causal Isolation:** When information density crosses a critical threshold, a node transitions into a `BLACK_HOLE` state—ceasing standard spatial transmission while preserving total system unitarity (no data is deleted).
3. **Hawking Radiation as Decompression:** Isolated nodes slowly leak micro-packets back into the active network layer over time.
4. **ER=EPR as Shared Memory:** Two spatially separated nodes can share a direct memory pointer (`shared_state`), allowing state updates inside an isolated black hole to reflect instantaneously on an entangled peer without traversing the spatial network.

## Quick Start
Requires Python 3.8+ (no external dependencies).

```bash
python3 network_sim.py
```

## Roadmap
- [x] **Phase 1:** Asynchronous node simulation, time dilation, Hawking radiation, and ER=EPR shared state.
- [ ] **Phase 2:** Formalizing the layered compression/decompression model for Quantum Error Correction (QEC).
- [ ] **Phase 3:** Circuit implementation and entropy testing on public quantum hardware (Qiskit / IBM Quantum).

