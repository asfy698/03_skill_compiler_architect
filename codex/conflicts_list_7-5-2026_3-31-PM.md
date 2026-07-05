# Conflicts List

Append new rows only. Do not delete earlier entries.

| timestamp | file | function_or_area | issue_type | conflict_details | suggested_resolution | status |
|---|---|---|---|---|---|---|
| | | | `md_py_mismatch` / `ambiguous_requirement` / `cross_file_dependency` / `missing_supporting_logic` / `risky_change` / `test_uncertainty` | | | `open` / `resolved` / `deferred` |
| 2026-07-05 04:09 PM IST | `server/core/event_bus.md` | `EventBus` locking contract | `md_py_mismatch` | Spec still says `threading.Lock`, but code now uses `threading.RLock` and includes `unsubscribe()` for websocket cleanup support. | Update the spec if docs are meant to mirror implementation, or keep the code note as the source of truth for the next run. | `open` |
| 2026-07-05 04:30 PM IST | `server/config/config_manager.py` | reload propagation | `cross_file_dependency` | Config updates still require external hot reload calls; the manager itself does not notify downstream components. | If propagation is required, add a callback or event notification hook in a follow-up pass. | `open` |
| 2026-07-05 04:30 PM IST | `server/core/logger.py` | system KPI fidelity | `missing_supporting_logic` | Hardware telemetry now captures network counters, but several benchmark fields still use simplified placeholder values. | Decide whether the project wants real system metrics or to keep these values intentionally mock-level. | `open` |
| 2026-07-05 04:30 PM IST | `server/pipeline/llm_handler.py` | intent parsing and generation | `missing_supporting_logic` | Tool routing and text responses remain keyword-based mock behavior rather than model-backed intent analysis. | Keep as mock behavior if that is intentional, or replace with a stronger LLM integration in a later phase. | `open` |
