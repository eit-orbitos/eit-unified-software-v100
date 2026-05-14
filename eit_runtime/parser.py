from dataclasses import dataclass

@dataclass
class Instruction:
    op: str
    args: list[str]
    line_no: int
    raw: str

VALID_OPS = {"LOAD", "STEP", "ASSERT", "PRINT", "SEAL", "END"}

def parse_program(text: str) -> list[Instruction]:
    instructions = []
    for i, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" in line and line.split(":", 1)[0].isupper():
            # Header line, not a runtime instruction
            continue
        parts = line.split()
        op = parts[0].upper()
        args = parts[1:]
        if op not in VALID_OPS:
            raise ValueError(f"Line {i}: unknown instruction '{op}'")
        instructions.append(Instruction(op=op, args=args, line_no=i, raw=raw))
    return instructions
