# English Quick Guide

Goal: make the EIT test runtime operational, not sleeping.

1. Open terminal in the repo folder.
2. Run: `python -m eit_runtime.run examples/test_program_001_home_path.eit`
3. Try your own `.eit` file using the same safety headers.
4. Use addresses from `C01-A1` to `C64-H8`.

Required headers:

```text
REALITY_BOUNDARY: SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY
NO_OVERCLAIM: ACTIVE
FINAL_REDBOOK_LOCK: NOT_AUTHORIZED
```

Basic commands:

```text
LOAD C01-A1
STEP C01-B2
ASSERT role CLUSTER_START
PRINT message
SEAL MY_TEST_PASS
END
```
