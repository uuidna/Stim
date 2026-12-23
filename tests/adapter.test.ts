import test from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import { gottesmanKnill, quantumlibMetadata, REPOSITORY } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream Stim`, () => {
  assert.equal(quantumlibMetadata().package, "stim");
  const gk = gottesmanKnill(10);
  assert.equal(gk.stabilizerBits, 210);
  assert.equal(gk.tableauBits, 420);
  assert.equal(gk.amplitudes, 1024);
  assert.equal(new Set(gottesmanKnill(4, 3).measurements).size, 1);
  assert.throws(() => gottesmanKnill(0), /at least 1/);
  assert.equal(existsSync(new URL("../src/mcp-client.ts", import.meta.url)), false);
});
