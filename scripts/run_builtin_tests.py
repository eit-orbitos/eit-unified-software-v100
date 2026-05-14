import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from eit_runtime.registry import generate_registry, validate_registry
from eit_runtime.parser import parse_program
from eit_runtime.safety import safety_scan
from eit_runtime.vm import EITVM

VALID_HEADER = """# test
REALITY_BOUNDARY: SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY
NO_OVERCLAIM: ACTIVE
FINAL_REDBOOK_LOCK: NOT_AUTHORIZED

"""

def main():
    total = 0
    passed = 0

    def run(name, fn):
        nonlocal total, passed
        total += 1
        try:
            ok = bool(fn())
        except Exception as exc:
            ok = False
            print(f"[FAIL] {name} exception={exc}")
        else:
            if ok:
                print(f"[PASS] {name}")
            else:
                print(f"[FAIL] {name}")
        passed += int(ok)

    registry = generate_registry()

    run("01 registry has exactly 4096 cells", lambda: len(registry) == 4096)
    run("02 C01-A1 exists and is first", lambda: registry["C01-A1"].index == 1)
    run("03 C64-H8 exists and is last", lambda: registry["C64-H8"].index == 4096)
    run("04 registry validates", lambda: validate_registry(registry)[0])
    run("05 parser reads valid commands", lambda: len(parse_program(VALID_HEADER + "LOAD C01-A1\nSTEP C01-H8\nEND\n")) == 3)
    run("06 safety scan passes valid headers", lambda: safety_scan(VALID_HEADER + "LOAD C01-A1\nEND\n")[0])
    run("07 safety scan blocks unsafe terms", lambda: not safety_scan(VALID_HEADER + "FLASH_FIRMWARE\n")[0])

    p1 = ROOT / "examples" / "test_program_001_home_path.eit"
    p2 = ROOT / "examples" / "test_program_002_cross_cluster.eit"
    p3 = ROOT / "examples" / "test_program_003_fail_closed.eit"

    run("08 test_program_001 returns PASS or SEALED", lambda: EITVM().run(p1.read_text(encoding="utf-8"))["status"] in ("PASS", "SEALED"))
    run("09 test_program_002 returns PASS or SEALED", lambda: EITVM().run(p2.read_text(encoding="utf-8"))["status"] in ("PASS", "SEALED"))
    run("10 test_program_003 returns FAIL_CLOSED", lambda: EITVM().run(p3.read_text(encoding="utf-8"))["status"] == "FAIL_CLOSED")

    print(f"Total: {total} PASS: {passed} FAIL: {total - passed}")
    return 0 if passed == total else 1

if __name__ == "__main__":
    raise SystemExit(main())
