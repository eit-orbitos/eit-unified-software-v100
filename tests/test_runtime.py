from pathlib import Path
from eit_runtime.registry import generate_registry, validate_registry
from eit_runtime.vm import EITVM

def test_registry_has_4096_cells():
    registry = generate_registry()
    ok, errors = validate_registry(registry)
    assert ok, errors
    assert len(registry) == 4096
    assert registry["C01-A1"].index == 1
    assert registry["C64-H8"].index == 4096

def test_home_path_program_passes():
    text = Path("examples/test_program_001_home_path.eit").read_text(encoding="utf-8")
    result = EITVM().run(text)
    assert result["status"] in ("PASS", "SEALED")
    assert result["active_address"] == "C01-H8"

def test_cross_cluster_program_passes():
    text = Path("examples/test_program_002_cross_cluster.eit").read_text(encoding="utf-8")
    result = EITVM().run(text)
    assert result["status"] in ("PASS", "SEALED")
    assert result["active_address"] == "C64-H8"

def test_fail_closed_without_headers():
    text = Path("examples/test_program_003_fail_closed.eit").read_text(encoding="utf-8")
    result = EITVM().run(text)
    assert result["status"] == "FAIL_CLOSED"
