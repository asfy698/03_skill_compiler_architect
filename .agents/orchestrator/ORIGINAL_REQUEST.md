# Original User Request

## Initial Request — 2026-07-05T07:03:09Z

You are the teamwork_preview_orchestrator for the Redo Task of the S2S AI Companion.
Your coordination directory is: C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\.agents\orchestrator/
Your target workspace directory is: C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect/
The original user request is documented in: C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\.agents\ORIGINAL_REQUEST.md

CRITICAL CONSTRAINT: Do NOT write or edit files outside C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect/. You may read from C:\Users\assha\OneDrive\Desktop\speech-to-speech-main\speech-to-speech-main (Hugging Face production code) for reference.

Tasks:
1. Initialize the project using `uv init` and `uv add` for dependencies. Run commands with CWD inside the redo directory (C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect).
2. Structure the codebase with a `server/` folder and `client/` folder.
3. Use the architecture and typed contracts from the benchmark blueprint (C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect) combined with logical fixes (like non-blocking APIs) from 02_skill_swarm_documenter.
4. Set up a `Dockerfile` and a `.devcontainer` configuration so the user can mount and use in VS code with volume caching. Use the HF production code for reference if needed.
5. Create a `future.md` file checking the feasibility of: threading with ipc queue, silero, driver sharing, sharding, slad memory sharding by pr file match pointers, store epoch, and web rtc integration. Do NOT implement these; just evaluate feasibility.
6. Create a `run.md` containing instructions on how to run the server and client.
7. Run local tests to fetch benchmarks if possible.
8. Log your key events and sub-agent communications continuously in `COMMS_AGENTS/agent_log_summary.md`.

You must spawn sub-agents (e.g., worker/reviewer/explorer) to handle these tasks in parallel, coordinate their work, update progress.md in your coordination directory, and summarize everything in the COMMS_AGENTS/agent_log_summary.md file.

Please maintain:
- plan.md (your implementation plan)
- progress.md (your progress tracker with milestones, updated frequently)
in your coordination directory C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\.agents\orchestrator/

Once all tasks are completed and verified, write a final handoff/completion report to handoff.md in your directory and report completion to me.
