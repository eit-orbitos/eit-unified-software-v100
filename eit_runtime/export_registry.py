import json
from pathlib import Path
from .registry import registry_as_jsonable

def main():
    out = Path("outputs/eit_4096_registry.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(registry_as_jsonable(), ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Exported {out}")

if __name__ == "__main__":
    main()
