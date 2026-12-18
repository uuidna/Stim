import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  assert.ok(tools.some((t) => t.name === "quantum-error-correction") && tools.some((t) => t.name === "algorithm"));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.classical, true);

  const steane = await callQpuTool("algorithm", { name: "steane" });
  assertProofReceipt(steane);
  assert.equal(steane.structuredContent.corrected, 14);

  const qec = await callQpuTool("quantum-error-correction", { code: "bit_flip", channel: "depolarize", sweep: [0.01, 0.05, 0.1] });
  assertProofReceipt(qec);
  assert.equal((qec.structuredContent.sweep as unknown[]).length, 3);

  await callQpuToolExpectError("quantum-error-correction", { code: "bit_flip", channel: "bit_flip", p: 2.5 });
});
