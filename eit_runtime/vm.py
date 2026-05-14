import json
from pathlib import Path
from .registry import generate_registry, validate_registry
from .parser import parse_program
from .safety import safety_scan
from .constants import VERSION, ARCHITECT, STATUS

class EITVM:
    def __init__(self):
        self.registry = generate_registry()
        self.active_address = None
        self.log = []
        ok, errors = validate_registry(self.registry)
        if not ok:
            raise RuntimeError("Registry validation failed: " + "; ".join(errors))

    def run(self, program_text: str) -> dict:
        safe, safety_errors = safety_scan(program_text)
        if not safe:
            return {
                "status": "FAIL_CLOSED",
                "version": VERSION,
                "errors": safety_errors,
                "log": self.log,
            }

        instructions = parse_program(program_text)
        status = "RUNNING"

        for instr in instructions:
            if instr.op == "LOAD":
                self._need_args(instr, 1)
                addr = instr.args[0]
                self._activate(addr, instr.line_no)

            elif instr.op == "STEP":
                self._need_args(instr, 1)
                addr = instr.args[0]
                self._activate(addr, instr.line_no)

            elif instr.op == "ASSERT":
                self._need_args(instr, 2)
                field, expected = instr.args[0], " ".join(instr.args[1:])
                self._assert(field, expected, instr.line_no)

            elif instr.op == "PRINT":
                message = " ".join(instr.args)
                self.log.append({"line": instr.line_no, "event": "PRINT", "message": message})

            elif instr.op == "SEAL":
                self._need_args(instr, 1)
                seal_name = "_".join(instr.args)
                self.log.append({"line": instr.line_no, "event": "SEAL", "seal": seal_name})
                status = "SEALED"

            elif instr.op == "END":
                status = "PASS" if status in ("RUNNING", "SEALED") else status
                self.log.append({"line": instr.line_no, "event": "END", "status": status})
                break

        return {
            "status": status if status != "RUNNING" else "PASS",
            "version": VERSION,
            "architect": ARCHITECT,
            "runtime_status": STATUS,
            "active_address": self.active_address,
            "log": self.log,
        }

    def _need_args(self, instr, count: int):
        if len(instr.args) < count:
            raise ValueError(f"Line {instr.line_no}: {instr.op} needs at least {count} argument(s)")

    def _activate(self, addr: str, line_no: int):
        if addr not in self.registry:
            raise ValueError(f"Line {line_no}: unknown address {addr}")
        cell = self.registry[addr]
        self.active_address = addr
        self.log.append({
            "line": line_no,
            "event": "ACTIVATE",
            "address": addr,
            "index": cell.index,
            "role": cell.role,
            "runtime_action": cell.runtime_action,
        })

    def _assert(self, field: str, expected: str, line_no: int):
        if self.active_address is None:
            raise ValueError(f"Line {line_no}: ASSERT before LOAD/STEP")
        cell = self.registry[self.active_address]
        actual = getattr(cell, field, None)
        if actual != expected:
            raise AssertionError(
                f"Line {line_no}: ASSERT failed at {self.active_address}: {field}={actual!r}, expected {expected!r}"
            )
        self.log.append({
            "line": line_no,
            "event": "ASSERT_PASS",
            "address": self.active_address,
            "field": field,
            "expected": expected,
        })
