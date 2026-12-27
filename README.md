# Stim · QPU Adapter

A fast stabilizer circuit library.

- **Upstream model**: <https://github.com/quantumlib/Stim>
- **Primary language**: C++
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `quantum-error-correction`, `algorithm`
- **QPU register address**: `fbab0a0b-f02e-5c9c-90e6-0773b9a0399b`

## Test

```bash
npm run test:native   # make test
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## QPU capacity

The QPU register's capacity, read live and multiplied out level by level (122 qubits in one UUID, 32 in a handle, 2^32 handles): see [QPU-CAPACITY.md](QPU-CAPACITY.md) and `node qpu-capacity.mjs`.
