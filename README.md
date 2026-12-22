![Magdala Labs | Benchmarks](docs/assets/inclination.png)

# Magdala Labs | Benchmarks

These are synthetic correctness checks, not measurements of model accuracy or speed. Run the [examples](https://github.com/Magda-la/examples) first to build both projects. Clone this repository alongside `examples`, `flashpoint` and `tokenfoundry`. From the parent directory in Bash:

```bash
set -eo pipefail
unset PYTHONPATH PYTHONHOME
(cd tokenfoundry && .venv/bin/python -B demo_rc.py) | python3 benchmarks/check.py core
(cd flashpoint/engine && sh ../../examples/square.sh) | python3 benchmarks/check.py worker
```

Expect eight checks for Core and three for the worker. A missing input must produce a refusal, not an invented observation. The worker must produce the right number **and** preserve the original attempt in its ledger. Malformed or inconsistent input fails the check.

For performance experiments follow [ML-001](https://github.com/Magda-la/research). Report each source revision, host configuration, failures, startup time and end-to-end time. Do not compare dispatch time with completed work.
