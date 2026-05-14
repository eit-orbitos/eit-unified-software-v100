# EIT Unified Software V100.1 — Windows Launcher водич

Created by: Mr. Toni Mladenovski  
Founder / Ideologist / Architect: Mr. Toni Mladenovski

## Што додава V100.1

V100.1 додава мал Windows launcher за програмот да може да се отвори со double-click.

Нови фајлови:

```text
EIT_LAUNCHER_WINDOWS.bat
EIT_LAUNCHER_WINDOWS_NO_CONSOLE.vbs
launcher/eit_launcher.py
scripts/run_builtin_tests.py
```

## Како се отвора

Double-click на:

```text
EIT_LAUNCHER_WINDOWS.bat
```

Launcher-от може да:

- пушти избран `.eit` program
- пушти built-in tests
- export 4096 registry
- отвори `outputs/` folder
- покаже safety status

## Windows safety

Launcher-от не менува Windows Registry.
Не инсталира drivers.
Не бара administrator permission.
Не менува system files.
Работи само со локални Python фајлови во project folder.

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
