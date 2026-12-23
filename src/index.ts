import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "Stim";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface GottesmanKnill {
  repository: string;
  name: "gottesman_knill";
  qubits: number;
  circuit: string;
  stabilizers: string[];
  stabilizerBits: number;
  tableauBits: number;
  amplitudes: number;
  measurements: boolean[];
  seed: number | null;
  stim: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  algorithms: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "stim_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function gottesmanKnill(qubits = 10, seed?: number): GottesmanKnill {
  return runPython<GottesmanKnill>(["gottesman_knill", String(qubits), ...(seed === undefined ? [] : [String(seed)])]);
}
