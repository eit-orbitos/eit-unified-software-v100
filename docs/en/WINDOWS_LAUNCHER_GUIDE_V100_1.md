# EIT Unified Software V100.1 — Windows Launcher Guide

Created by: Mr. Toni Mladenovski  
Founder / Ideologist / Architect: Mr. Toni Mladenovski

## What V100.1 adds

V100.1 adds a small Windows launcher so the EIT runtime can be opened by double-click.

New files:

```text
EIT_LAUNCHER_WINDOWS.bat
EIT_LAUNCHER_WINDOWS_NO_CONSOLE.vbs
launcher/eit_launcher.py
scripts/run_builtin_tests.py
```

## How to open

Double-click:

```text
EIT_LAUNCHER_WINDOWS.bat
```

The launcher can:

- run selected `.eit` programs
- run built-in tests
- export the 4096 registry
- open the `outputs/` folder
- show safety status

## Windows safety

The launcher does not edit the Windows Registry.
It does not install drivers.
It does not require administrator permission.
It does not change system files.
It only runs local Python files inside this project folder.

Safety status:

```text
SAFE_SOFTWARE_ONLY: ACTIVE
SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY: ACTIVE
NO_WINDOWS_REGISTRY_EDIT: ACTIVE
NO_DRIVER_INSTALL: ACTIVE
NO_ADMIN_REQUIRED: ACTIVE
NO_HARDWARE_ACTION: ACTIVE
NO_FIRMWARE_ACTION: ACTIVE
NO_REAL_WORLD_CONTROL: ACTIVE
NO_OVERCLAIM: ACTIVE
FINAL_REDBOOK_LOCK: NOT_AUTHORIZED
```
