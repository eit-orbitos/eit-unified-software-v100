# Македонски брз водич

Цел: EIT test runtime да биде оперативен, да не „спие“.

1. Отвори terminal во repo folder.
2. Пушти: `python -m eit_runtime.run examples/test_program_001_home_path.eit`
3. Направи свој `.eit` test program со истите safety headers.
4. Користи адреси од `C01-A1` до `C64-H8`.

Задолжителни headers:

```text
REALITY_BOUNDARY: SYMBOLIC_SOFTWARE_DOCUMENTATION_ONLY
NO_OVERCLAIM: ACTIVE
FINAL_REDBOOK_LOCK: NOT_AUTHORIZED
```

Основни команди:

```text
LOAD C01-A1
STEP C01-B2
ASSERT role CLUSTER_START
PRINT poraka
SEAL MOJ_TEST_PASS
END
```
