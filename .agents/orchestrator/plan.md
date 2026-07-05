# Implementation Plan - Redo Task Skill Compiler Architect

## Objective
Initialize the Redo project using `uv`, structure the codebase under `server/` and `client/` folders, set up Docker and `.devcontainer`, analyze future items in `future.md`, create instructions in `run.md`, establish the typing contracts and non-blocking APIs, run benchmark tests, and log events in `COMMS_AGENTS/agent_log_summary.md`.

## Milestones

### Milestone 1: Project Initialization & Environment Setup
- Initialize the target workspace with `uv init`.
- Add dependencies from reference project using `uv add` (FastAPI, uvicorn, websockets, pydantic, rich, numpy, sounddevice, soundfile, etc.).
- Create `Dockerfile` and `.devcontainer` directory and configuration files.
- Verify environment with a basic check.
- **Verification**: Run `uv run python -c "import fastapi"` and verify it works.

### Milestone 2: Codebase Structuring (Client & Server)
- Create `server/` and `client/` directories.
- Implement server-side components (using the blueprint and non-blocking fixes):
  - `server/config/config_manager.py`
  - `server/core/logger.py`
  - `server/core/event_bus.py`
  - `server/core/mqtt_handler.py`
  - `server/pipeline/vad_handler.py`
  - `server/pipeline/stt_handler.py`
  - `server/pipeline/llm_handler.py`
  - `server/pipeline/tts_handler.py`
  - `server/pipeline/fer_handler.py`
  - `server/pipeline/orchestrator.py`
  - `server/api/gateway_server.py`
- Implement client-side components:
  - `client/pi_audio_client.py`
  - `client/pi_vision_client.py`
- Implement companion documentation (`.md` files) for each component.
- **Verification**: Check if files are placed in correct paths with correct typing contracts.

### Milestone 3: Future Feasibility Analysis & Documentation
- Evaluate the feasibility of:
  - Threading with IPC queue
  - Silero VAD
  - Driver sharing
  - Sharding
  - SLAD memory sharding by PR file match pointers
  - Store epoch
  - WebRTC integration
- Write findings to `future.md`.
- Create `run.md` with instructions on how to run both the server and client.
- **Verification**: Verify both files are generated and contain valid information.

### Milestone 4: Local Benchmarks & E2E Verification
- Establish a mock test suite (`tests/test_suite.py`).
- Run local unit and benchmark tests using the mock test suite.
- Continuously record progress and subagent communication in `COMMS_AGENTS/agent_log_summary.md`.
- **Verification**: Output of pytest must pass.

---

## Strategy for Subagent Dispatch
1. **Infrastructure & Environment Worker**: Initialize `uv`, write `Dockerfile`, `.devcontainer/devcontainer.json`, dependencies, and first draft of `run.md` & `future.md`.
2. **Pipeline Implementation Worker**: Write `server/` and `client/` components based on the blueprint and non-blocking fixes, along with typing contracts and companion docs.
3. **Reviewer & Challenger**: Review the implementation, check typing contracts, run the tests, and verify performance benchmarks.
4. **Forensic Auditor**: Ensure there is no cheating or code fabrication.
