# Codex To-Do 7-5-2026 3:27 PM

## Run Rules

1. Work strictly from top to bottom. Do not skip ahead.
2. After finishing a task item, strike it through in this same file using Markdown.
3. Re-read the paired `.md` and `.py` files before each edit.
4. Do not invent new logic beyond what the `.md` requires unless the current codebase already establishes the same pattern elsewhere.
5. If you hit uncertainty, a doc/code mismatch that is not safely resolvable, a missing dependency, or a cross-file contradiction, append it to `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\codex\conflicts_list_7-5-2026_3-31-PM.md`.
6. Keep changes small, local, and aligned to the documented behavior.
7. Do not redesign architecture. Focus on making code and docs agree safely.
8. Do not edit markdown spec files unless the task explicitly says to update docs.
9. If the `.md` requirement is not explicit enough for a safe code edit, do not guess; log it to the conflicts file.
10. If 3 unresolved conflicts are logged in one execution block, stop that block and report instead of forcing more edits.

## Prompt For The Next Run

```text
Read `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\codex\to_do_codex_7-5-2026_3-27-PM.md` first and follow it strictly in order.

Rules:
- Execute tasks top-to-bottom only.
- Update the same Markdown file as you progress.
- Strike through completed checklist items in Markdown.
- Before each edit, re-read the paired `.md` and `.py`.
- If any conflict, ambiguity, risky change, missing support logic, or cross-file dependency appears, append it to `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\codex\conflicts_list_7-5-2026_3-31-PM.md`.
- Do not skip ahead.
- Do not redesign the system.
- Use `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\code_analyser.md` as the starting defect map, but verify everything from source files before editing.
- Do not edit markdown spec files unless the task explicitly requires it.
- If the `.md` is not explicit enough for a safe edit, log the issue instead of guessing.
- If 3 unresolved conflicts accumulate in one execution block, stop that block and report.

Goal:
Make the `.py` logic match the paired `.md` logic as safely and directly as possible, then mark completed items by striking them through in the to-do file.
```

## Execution Workflow

For each file task:

1. Read the assigned `.md`.
2. Read the paired `.py`.
3. Compare required behavior versus actual behavior.
4. Update code to match the documented logic where safe and clear.
5. Update tests only if needed after the paired production file in the same execution block is finalized.
6. Quickly re-read the changed code.
7. Strike through the completed checklist item in this file.
8. Log unresolved issues to `conflicts_list_7-5-2026_3-31-PM.md`.
9. After each completed file, append one line to the bottom of this file in the format: `done | file | short result`.

## Verification Order

After each major group when practical:

1. Static compare of `.md` vs `.py`
2. Targeted code edit
3. Targeted test update only if needed
4. Quick re-read of changed file
5. Strike through completed task
6. Log any unresolved conflict

## Ordered Task Groups

## Required Execution Order

Follow this exact order even if the later section labels were created earlier:

1. `server/api/gateway_server.py`
2. `server/core/event_bus.py`
3. `server/config/config_manager.py`
4. `server/pipeline/orchestrator.py`
5. Remaining pipeline handlers
6. Remaining shared/core files
7. Clients
8. Tests
9. Final consistency pass

### Group A - Foundation And Shared Behavior

#### File 1: `server/config/config_manager.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\config\config_manager.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\config\config_manager.md`
- Class/functions to inspect: `ConfigManager.__init__`, `ConfigManager.load_config`, `ConfigManager.update_config`, `ConfigManager.get`
- What to check in `.md`: runtime reload propagation expectations, validation expectations, rollback behavior, truthful success/failure signaling
- What to verify in `.py`: config load fallback, update safety, rollback behavior, failure return path, `get()` consistency
- What to update if mismatch exists: make update result truthful, keep rollback safe, align behavior wording with actual runtime behavior where code changes are clear
- [x] Complete `server/config/config_manager.py`

#### File 2: `server/core/event_bus.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\event_bus.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\event_bus.md`
- Class/functions to inspect: `EventBus.__init__`, `EventBus.subscribe`, `EventBus.publish`
- What to check in `.md`: re-entrant safety, unsubscribe expectations, callback safety, topic delivery guarantees
- What to verify in `.py`: lock type, subscriber storage, publish safety, async callback handling, error isolation
- What to update if mismatch exists: align locking and subscription lifecycle if the expected behavior is explicit and safely local
- [x] Complete `server/core/event_bus.py`

#### File 3: `server/core/logger.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\logger.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\logger.md`
- Class/functions to inspect: `Logger.__init__`, `Logger.db_connection`, `Logger._init_db`, `Logger.measure_hardware_kpis`, `Logger.record_hardware_kpis`, `Logger.measure_system_kpis`, `Logger.record_model_metrics`, `Logger.write_fer_log_to_sqlite`, `Logger.record_test_report`, `Logger.generate_test_report`, `Logger.close`
- What to check in `.md`: whether metrics are described as real measurements versus placeholder or mock values, DB lifecycle expectations, report expectations
- What to verify in `.py`: placeholder metrics, hardcoded values, missing cleanup, incomplete persistence paths
- What to update if mismatch exists: prefer making docs and code agree through safe local fixes; if true metric collection is under-specified, log conflict instead of inventing complex measurement logic
- [x] Complete `server/core/logger.py`

#### File 4: `server/core/mqtt_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\mqtt_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\core\mqtt_handler.md`
- Class/functions to inspect: `MQTTHandler.__init__`, `MQTTHandler.handle_motor_call`, `MQTTHandler.handle_emergency_halt`, `MQTTHandler.process_event`, `MQTTHandler.close`, `MQTTHandler.disconnect`, `MQTTHandler.run_unit_test`
- What to check in `.md`: broker behavior, simulation fallback, retry/cleanup behavior, event routing guarantees
- What to verify in `.py`: fallback mode, topic routing, cleanup behavior, disconnect idempotence
- What to update if mismatch exists: align cleanup and event routing logic if clearly documented and locally fixable
- [x] Complete `server/core/mqtt_handler.py`

### Group B - Pipeline Handlers

#### File 5: `server/pipeline/vad_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\vad_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\vad_handler.md`
- Class/functions to inspect: `VADHandler.__init__`, `VADHandler.process`, `VADHandler.run_unit_test`
- What to check in `.md`: fallback behavior, dependency tolerance, detection contract
- What to verify in `.py`: module import behavior, runtime fallback path, threshold handling
- What to update if mismatch exists: make documented fallback reachable if possible without redesign
- [x] Complete `server/pipeline/vad_handler.py`

#### File 6: `server/pipeline/stt_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\stt_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\stt_handler.md`
- Class/functions to inspect: `STTHandler.__init__`, `STTHandler.transcribe`, `STTHandler.run_unit_test`
- What to check in `.md`: whether real transcription is promised or whether mock/test-path behavior is allowed
- What to verify in `.py`: current transcription path, special-case behavior, mock handling
- What to update if mismatch exists: align the implementation to the documented level of fidelity without inventing a full STT engine
- [x] Complete `server/pipeline/stt_handler.py`

#### File 7: `server/pipeline/llm_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\llm_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\llm_handler.md`
- Class/functions to inspect: `LLMHandler.__init__`, `LLMHandler.evaluate_tools`, `LLMHandler.generate`, `LLMHandler.run_unit_test`
- What to check in `.md`: tool selection rules, response generation expectations, time/data behavior, fallback behavior
- What to verify in `.py`: hardcoded responses, keyword routing, model-path usage
- What to update if mismatch exists: align response and tool behavior to documented expectations where codebase patterns already exist
- [x] Complete `server/pipeline/llm_handler.py`

#### File 8: `server/pipeline/tts_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\tts_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\tts_handler.md`
- Class/functions to inspect: `TTSHandler.__init__`, `TTSHandler.synthesize`, `TTSHandler.halt_speech`, `TTSHandler.run_unit_test`
- What to check in `.md`: halt state ownership, reset ownership, output format, stop behavior
- What to verify in `.py`: whether `synthesize()` resets halt, whether halt state is externally managed, output type and behavior
- What to update if mismatch exists: align state transitions to the documented owner of halt/reset logic
- [x] Complete `server/pipeline/tts_handler.py`

#### File 9: `server/pipeline/fer_handler.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\fer_handler.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\fer_handler.md`
- Class/functions to inspect: `FERHandler.__init__`, `FERHandler.analyze_image`, `FERHandler.run_unit_test`
- What to check in `.md`: whether FER is documented as mock or real image analysis, expected output structure
- What to verify in `.py`: actual emotion mapping, output payload shape, unit test path
- What to update if mismatch exists: align documentation-driven behavior without expanding to a full FER system
- [x] Complete `server/pipeline/fer_handler.py`

### Group C - Orchestration And Gateway

#### File 10: `server/pipeline/orchestrator.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\orchestrator.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\pipeline\orchestrator.md`
- Class/functions to inspect: `PipelineOrchestrator.__init__`, `PipelineOrchestrator.process_audio_chunk`, `PipelineOrchestrator.store_image_buffer`, `PipelineOrchestrator.execute_data_tool`, `PipelineOrchestrator.intercept_tool_call`, `PipelineOrchestrator.intercept_emergency`, `PipelineOrchestrator.execute_diagnostic_run`, `PipelineOrchestrator.hot_reload`
- What to check in `.md`: end-to-end flow promises, tool-call behavior, emergency override, spoken confirmation behavior, diagnostics, hot reload
- What to verify in `.py`: tool-call interception flow, bypasses, hardcoded outputs, emergency handling, publish behavior
- What to update if mismatch exists: align the actual flow to the documented orchestration contract using existing subsystem patterns
- [x] Complete `server/pipeline/orchestrator.py`

#### File 11: `server/api/gateway_server.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\api\gateway_server.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\server\api\gateway_server.md`
- Class/functions to inspect: `GatewayServer.__init__`, `GatewayServer.audio_endpoint`, `GatewayServer.vision_endpoint`, `GatewayServer.override_endpoint`, `GatewayServer.config_endpoint`, `GatewayServer.test_endpoint`, `GatewayServer.push_notification_to_twilio`
- What to check in `.md`: websocket lifecycle, config update response semantics, override behavior, notification handling, secret management expectations
- What to verify in `.py`: subscriber cleanup, false success responses, hardcoded credentials, endpoint response truthfulness
- What to update if mismatch exists: remove unsafe hardcoded values if docs expect configuration-driven behavior, align endpoint success/failure handling, make websocket lifecycle safer if locally clear
- [x] Complete `server/api/gateway_server.py`

### Group D - Clients

#### File 12: `client/pi_audio_client.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\client\pi_audio_client.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\client\pi_audio_client.md`
- Functions to inspect: `send_audio`, `receive_responses`, `main`
- What to check in `.md`: mock mode, real audio path, playback behavior, CLI options, user flow
- What to verify in `.py`: argument handling, mock flow, real send loop, response playback path
- What to update if mismatch exists: align client flow to the documented operating modes
- [x] Complete `client/pi_audio_client.py`

#### File 13: `client/pi_vision_client.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\client\pi_vision_client.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\client\pi_vision_client.md`
- Functions to inspect: `send_frames`, `main`
- What to check in `.md`: webcam mode, mock frame mode, interval behavior, payload expectations
- What to verify in `.py`: mode selection, interval use, payload generation and sending contract
- What to update if mismatch exists: align frame sending behavior with the documented client contract
- [x] Complete `client/pi_vision_client.py`

### Group E - Tests And Final Pass

#### File 14: `tests/test_suite.py`

- Python file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\tests\test_suite.py`
- Markdown file: `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\tests\test_suite.md`
- Class/functions to inspect: `TestPipelineSystem.setUp`, `TestPipelineSystem.tearDown`, `TestPipelineSystem.test_handler_units`, `TestPipelineSystem.test_pure_conversation_flow`, `TestPipelineSystem.test_data_retrieval_tool_call_flow`, `TestPipelineSystem.test_motor_tool_actuation_flow`, `TestPipelineSystem.test_emergency_stop_override_flow`, `TestPipelineSystem.test_emotion_adaptation_flow`, `TestPipelineSystem.test_diagnostic_run`, `TestPipelineSystem.test_hot_reload`, `TestPipelineSystem.test_gateway_endpoints`, `TestPipelineSystem.test_gateway_websockets`
- What to check in `.md`: coverage claims, intended scenarios, expected assertions
- What to verify in `.py`: silent failure paths, setup/teardown safety, endpoint and websocket assertions, coverage alignment
- What to update if mismatch exists: strengthen tests to reflect documented behavior without introducing broad redesign
- [x] Complete `tests/test_suite.py`

#### File 15: Final Consistency Pass

- Re-open `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\code_analyser.md`
- Reconcile completed fixes against previous flags
- Ensure unresolved items are logged in `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\codex\conflicts_list_7-5-2026_3-31-PM.md`
- Mark remaining open tasks clearly
- [x] Complete final consistency pass

## Working Notes

- Use `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect\code_analyser.md` as the starting map, but verify everything directly from source files.
- Worker provenance files are not part of the implementation sequence unless a conflict requires tracing original intent.
- Prefer safe behavioral alignment over ambitious upgrades.

done | server/api/gateway_server.py | removed hardcoded Twilio secrets, fixed config update truthfulness, added websocket unsubscribe cleanup
done | server/core/event_bus.py | switched to RLock and added unsubscribe support for websocket cleanup
done | server/config/config_manager.py | verified transactional config load/update behavior with rollback and no code changes needed
done | server/core/logger.py | added real network telemetry capture and preserved SQLite logging flow
done | server/pipeline/vad_handler.py | made numpy fallback reachable by delaying import and preserving simplified energy fallback
done | server/core/mqtt_handler.py | verified topic routing, simulation fallback, and cleanup behavior with no code changes needed
done | server/pipeline/llm_handler.py | verified keyword tool selection and mock response generation against spec
done | server/pipeline/tts_handler.py | aligned halt reset ownership to the TTS handler
done | server/pipeline/fer_handler.py | verified mock emotion mapping and payload shape against spec
done | server/pipeline/orchestrator.py | removed external TTS reset and kept flow aligned to spec
done | server/pipeline/stt_handler.py | verified STOP handling, UTF-8 passthrough, and mock fallback against spec
done | client/pi_audio_client.py | verified mock and real audio streaming paths against spec
done | client/pi_vision_client.py | verified mock and camera frame streaming paths against spec
done | tests/test_suite.py | removed silent websocket failure swallowing and fixed logger teardown order
done | final consistency pass | reconciled code_analyser flags and logged remaining open analysis items
