"""Stim algorithms computed locally with the upstream stim package."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any

import stim

REPOSITORY = "Stim"
UPSTREAM = "https://github.com/quantumlib/Stim"
ALGORITHMS = ("gottesman_knill",)


def gottesman_knill(qubits: int = 10, seed: int | None = None) -> dict[str, Any]:
    """Run a GHZ Clifford circuit on stim.TableauSimulator and report its tableau and outcomes."""
    if qubits < 1:
        raise ValueError(f"qubits must be at least 1, got {qubits}")
    circuit = stim.Circuit()
    circuit.append("H", [0])
    for target in range(1, qubits):
        circuit.append("CX", [0, target])
    sim = stim.TableauSimulator(seed=seed)
    sim.do_circuit(circuit)
    generators = sim.canonical_stabilizers()
    tableau_bits = sum(int(a.size) for a in sim.current_inverse_tableau().to_numpy())
    measurements = [bool(m) for m in sim.measure_many(*range(qubits))]
    return {
        "repository": REPOSITORY,
        "name": "gottesman_knill",
        "qubits": qubits,
        "circuit": str(circuit),
        "stabilizers": [str(g) for g in generators],
        "stabilizerBits": sum(2 * len(g) + 1 for g in generators),
        "tableauBits": tableau_bits,
        "amplitudes": 2**qubits,
        "measurements": measurements,
        "seed": seed,
        "stim": version("stim"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "stim",
        "version": version("stim"),
        "algorithms": list(ALGORITHMS),
    }
