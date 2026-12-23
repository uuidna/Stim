# Stim · QPU Adapter

A fast stabilizer circuit library.

- **Upstream model**: <https://github.com/quantumlib/Stim>
- **Primary language**: C++
- **Computed by**: the upstream `stim` package, locally (`gottesman_knill`: `stim.TableauSimulator`); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with stim installed)
npm test              # node --test tests/adapter.test.ts
```
