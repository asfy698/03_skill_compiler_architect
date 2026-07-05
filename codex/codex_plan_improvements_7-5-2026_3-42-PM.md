Human-readable timestamp:
- `7-5-2026_3-27-PM` = `2026-07-05 03:27:29 PM IST`

Mandatory plan improvements only:

1. Add a hard stop rule for scope control
- In [to_do_codex_7-5-2026_3-27-PM.md](C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\codex\to_do_codex_7-5-2026_3-27-PM.md), add:
- “Do not edit markdown spec files unless the task explicitly says to update docs.”
- Why: prevents drift and saves tokens.

2. Add a max-conflict threshold
- Add:
- “If 3 unresolved conflicts are logged in one group, stop that group and move to the next file only if the conflict is isolated; otherwise stop and report.”
- Why: avoids low-reasoning loops and wasted edits.

3. Reorder execution for highest payoff
- Better order:
- `gateway_server.py`
- `event_bus.py`
- `config_manager.py`
- `orchestrator.py`
- then pipeline handlers
- then clients
- then tests
- Why: gateway/event bus/config/orchestrator create cross-file behavior; fixing leaf handlers first can cause rework.

4. Add “edit only if clear” rule
- Add:
- “If the `.md` requirement is not explicit enough for a safe code edit, do not guess; log to `conflicts_list_7-5-2026_3-31-PM.md`.”
- Why: essential for low-temperature, low-drift execution.

5. Narrow test-edit policy
- Replace current test guidance with:
- “Do not modify tests until the paired production file in the same task group is finalized.”
- Why: reduces churn and token waste.

6. Add final output format requirement
- Add:
- “After each completed file, append one line: `done | file | short result`.”
- Why: makes progress machine-readable and easy for the next model.

Recommendation for next model:
- Use `mini medium` if it will edit code.
- Use `mini low` only if it is mainly checking boxes, making very small local fixes, and logging conflicts.
- For this repo, I recommend `mini medium` because there are cross-file interactions and conflict handling.

Most important single change:
- Reorder to `gateway/event_bus/config/orchestrator` first. This gives the best efficiency gain.
