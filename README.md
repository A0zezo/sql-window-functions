# sql-window-functions

The five window-function patterns that cover most analytics work, runnable against in-memory SQLite with no setup: running totals, dense ranking, lag deltas, moving averages, lead lookups.

## Real output (python demo.py, 10 rows of two-region sales data)

```
-- running total per region
    2026-01-01 | east | 120.0 | 120.0
    2026-01-02 | east | 90.0 | 210.0
    2026-01-03 | east | 300.0 | 510.0
-- dense rank of days by amount within region
    2026-01-03 | east | 300.0 | 1
    2026-01-04 | east | 210.0 | 2
    2026-01-01 | east | 120.0 | 3
-- day-over-day change with LAG
    2026-01-02 | east | 90.0 | -30.0
    2026-01-03 | east | 300.0 | 210.0
-- 3-row moving average per region
    2026-01-03 | west | 143.3
    2026-01-04 | west | 156.7
-- next-day amount with LEAD
    2026-01-04 | 210.0 | 60.0
    2026-01-05 | 60.0 | None
```

(Output trimmed here for readability; the demo prints every row.)

## Notes

- SQLite 3.25+ supports all of these. The same syntax works on PostgreSQL; DuckDB too.
- Tests verify each pattern against hand-computed results and check the demo runs end to end.

## Run

```
python demo.py
python -m pytest -q   # 5 tests
```
