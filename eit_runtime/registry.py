from dataclasses import dataclass, asdict
from .constants import ROWS, COLS, CLUSTERS, TOTAL_CELLS, REALITY_BOUNDARY, NO_OVERCLAIM

@dataclass(frozen=True)
class Cell:
    address: str
    cluster: str
    coordinate: str
    index: int
    role: str
    runtime_action: str
    boundary: str = REALITY_BOUNDARY
    no_overclaim: str = NO_OVERCLAIM

def generate_registry() -> dict[str, Cell]:
    """
    Generates the full 4096-cell EIT operational test registry.
    Address format: C01-A1 ... C64-H8.
    """
    registry = {}
    idx = 1
    for c in range(1, CLUSTERS + 1):
        cluster = f"C{c:02d}"
        for row in ROWS:
            for col in COLS:
                coord = f"{row}{col}"
                addr = f"{cluster}-{coord}"
                if addr.endswith("-A1"):
                    role = "CLUSTER_START"
                elif addr.endswith("-H8"):
                    role = "CLUSTER_OMEGA_SEAL"
                else:
                    role = "RUNTIME_CELL"
                registry[addr] = Cell(
                    address=addr,
                    cluster=cluster,
                    coordinate=coord,
                    index=idx,
                    role=role,
                    runtime_action=f"ACTIVATE_{addr.replace('-', '_')}",
                )
                idx += 1
    assert len(registry) == TOTAL_CELLS
    return registry

def registry_as_jsonable() -> list[dict]:
    return [asdict(cell) for cell in generate_registry().values()]

def validate_registry(registry: dict[str, Cell]) -> tuple[bool, list[str]]:
    errors = []
    if len(registry) != TOTAL_CELLS:
        errors.append(f"Expected {TOTAL_CELLS} cells, got {len(registry)}")
    expected_first = "C01-A1"
    expected_last = "C64-H8"
    if expected_first not in registry:
        errors.append("Missing C01-A1")
    if expected_last not in registry:
        errors.append("Missing C64-H8")
    indexes = [cell.index for cell in registry.values()]
    if sorted(indexes) != list(range(1, TOTAL_CELLS + 1)):
        errors.append("Index continuity failed")
    for addr, cell in registry.items():
        if cell.boundary != REALITY_BOUNDARY:
            errors.append(f"Boundary mismatch at {addr}")
        if cell.no_overclaim != NO_OVERCLAIM:
            errors.append(f"No-overclaim mismatch at {addr}")
    return (len(errors) == 0), errors
