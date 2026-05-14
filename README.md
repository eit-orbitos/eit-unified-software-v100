# EIT Unified Software V100 — Operational Test Runtime

Created by: Mr. Toni Mladenovski  
Founder / Ideologist / Architect: Mr. Toni Mladenovski

Status: `EXPERIMENTAL_OPERATIONAL_TEST_RUNTIME`

This is a small but fully runnable EIT Program Language test runtime.

It includes:
- full 4096-cell registry generator: `C01-A1` through `C64-H8`
- safety scan with fail-closed behavior
- `.eit` program parser
- VM runner
- 3 example programs
- tests
- English, Macedonian, and Chinese quick guides

## Safety boundary

`REALITY_BOUNDARY: SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY`  
`NO_OVERCLAIM: ACTIVE`  
`FINAL_REDBOOK_LOCK: NOT_AUTHORIZED`

It does not control hardware, firmware, telecom, GPS, aircraft, satellites, surveillance systems, or real-world infrastructure.

## Run

From the repo folder:

```bash
python -m eit_runtime.run examples/test_program_001_home_path.eit
python -m eit_runtime.run examples/test_program_002_cross_cluster.eit
python -m eit_runtime.run examples/test_program_003_fail_closed.eit
```

The third program should fail closed on purpose.

## Export the 4096 registry

```bash
python -m eit_runtime.export_registry
```

## Run tests

```bash
python -m pytest tests
```

If pytest is not installed, the runtime can still run with standard Python.


---

## V100.1 Windows Launcher Upgrade

V100.1 adds a double-click Windows launcher.

Run on Windows:

```bat
EIT_LAUNCHER_WINDOWS.bat
```

Or run directly:

```bat
python launcher\eit_launcher.py
```

The launcher can run `.eit` programs, run built-in tests, export the 4096 registry, and open the outputs folder.

Safety boundary:

```text
NO_WINDOWS_REGISTRY_EDIT
NO_DRIVER_INSTALL
NO_ADMIN_REQUIRED
NO_HARDWARE_ACTION
NO_FIRMWARE_ACTION
NO_REAL_WORLD_CONTROL
```
