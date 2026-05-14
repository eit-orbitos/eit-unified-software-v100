import argparse
import json
from pathlib import Path
from .vm import EITVM

def main():
    parser = argparse.ArgumentParser(description="EIT V100 operational test runtime")
    parser.add_argument("program", help="Path to .eit program")
    parser.add_argument("--out", default="outputs/last_run.json", help="Output JSON path")
    args = parser.parse_args()

    program_path = Path(args.program)
    text = program_path.read_text(encoding="utf-8")
    vm = EITVM()
    result = vm.run(text)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result.get("status") not in ("PASS", "SEALED"):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
