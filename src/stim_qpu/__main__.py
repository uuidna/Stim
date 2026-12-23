"""JSON command line: python -m stim_qpu metadata | python -m stim_qpu gottesman_knill <qubits> [seed]."""

from __future__ import annotations

import json
import sys

from .adapter import gottesman_knill, quantumlib_metadata


def main(argv: list[str]) -> int:
    if argv[:1] == ["metadata"]:
        result = quantumlib_metadata()
    elif argv[:1] == ["gottesman_knill"] and len(argv) in (2, 3):
        try:
            result = gottesman_knill(int(argv[1]), int(argv[2]) if len(argv) == 3 else None)
        except ValueError as error:
            print(json.dumps({"error": str(error)}))
            return 2
    else:
        print(json.dumps({"error": "usage: metadata | gottesman_knill <qubits> [seed]"}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
