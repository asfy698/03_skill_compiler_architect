# Code Analyser

This file is a strict review of each Python file and its paired markdown file.

Legend:
- `implemented`: core logic exists and roughly matches the stated purpose
- `partial`: logic exists but is simplified, mock-heavy, or only partly matches the stated purpose
- `mismatch`: markdown describes behavior that the Python file does not actually implement
- `flag`: `yes` means at least one logic flaw or meaningful doc/code mismatch was found

| py file | md file | code logic status | md to py status | findings | flag |
|---|---|---|---|---|---|
| `client/pi_audio_client.py` | `client/pi_audio_client.md` | implemented | aligned | Real websocket send/receive flow exists, plus mock mode and `--send-msg`. Main limitation is that real playback/capture depends on optional local libraries and the mock loop is the practical path. | no |
| `client/pi_vision_client.py` | `client/pi_vision_client.md` | implemented | aligned | Real webcam and mock frame streaming both exist. Logic is simple but consistent with the markdown. | no |
| `server/config/config_manager.py` | `server/config/config_manager.md` | implemented | partial | Config loading, update, rollback, and `get()` are present. Markdown implies broader runtime reload coordination, but the class itself does not notify other components or event buses. | yes |
| `server/core/event_bus.py` | `server/core/event_bus.md` | implemented | partial | Publish/subscribe logic is present for sync and async callbacks. Markdown says re-entrant lock, but code uses `threading.Lock`, not `threading.RLock`. There is also no unsubscribe path, so long-lived websocket subscriptions can accumulate. | yes |
| `server/core/logger.py` | `server/core/logger.md` | partial | partial | SQLite tables and write paths are implemented. Hardware and system KPI methods use placeholder values for several metrics, and network stats mentioned in docs are not actually measured. | yes |
| `server/core/mqtt_handler.py` | `server/core/mqtt_handler.md` | implemented | aligned | Event-to-topic routing, simulation fallback, and cleanup are present. Logic is straightforward and matches the doc. | no |
| `server/pipeline/vad_handler.py` | `server/pipeline/vad_handler.md` | partial | partial | RMS-based detection logic exists and mostly matches the doc. Major flaw: `numpy` is imported at module import time, so the fallback branch inside `process()` cannot help if `numpy` is missing because the module will fail before the class is usable. | yes |
| `server/pipeline/stt_handler.py` | `server/pipeline/stt_handler.md` | partial | partial | The handler supports `STOP`, UTF-8 test strings, and a default mock transcription. It does not actually transcribe PCM audio, so the markdown overstates the real STT behavior. | yes |
| `server/pipeline/llm_handler.py` | `server/pipeline/llm_handler.md` | partial | partial | Tool detection and response generation exist, but both are keyword-based mocks. Time responses are hardcoded, and there is no real intent parsing or model-backed generation. | yes |
| `server/pipeline/tts_handler.py` | `server/pipeline/tts_handler.md` | partial | mismatch | Text-to-bytes conversion and halt state exist. The markdown says `synthesize()` resets the halt state, but the code does not do that; the reset is done externally by the orchestrator. It also does not generate real audio, only UTF-8 bytes. | yes |
| `server/pipeline/fer_handler.py` | `server/pipeline/fer_handler.md` | partial | aligned | The logic is intentionally mock-level: `b"sad_image"` maps to sad, everything else maps to neutral. It matches the markdown, but it is not real image analysis. | yes |
| `server/pipeline/orchestrator.py` | `server/pipeline/orchestrator.md` | implemented | partial | Main pipeline wiring is present: VAD boundary, STT, LLM/tool path, TTS publish, FER path, hot reload, diagnostics. Flaws: data tool output is hardcoded to `14:00`, motor tool path bypasses spoken confirmation entirely, and behavior is more mock-oriented than the markdown suggests. | yes |
| `server/api/gateway_server.py` | `server/api/gateway_server.md` | implemented | partial | REST and websocket endpoints are implemented and wired to the orchestrator. Important flaws: Twilio credentials are hardcoded in source, each audio websocket adds a new `speech_response` subscriber with no unsubscribe, and `/api/config` returns success even if `update_config()` fails. | yes |
| `tests/test_suite.py` | `tests/test_suite.md` | implemented | partial | The suite covers handlers, orchestrator paths, gateway endpoints, and websocket flows. Flaws: the markdown omits the gateway tests, websocket audio assertions are wrapped in a broad `try/except` that can let failures pass silently, and `tearDown()` removes the DB without closing the logger connection first. | yes |

## Summary

- Strongest files: `client/pi_audio_client.py`, `client/pi_vision_client.py`, `server/core/mqtt_handler.py`
- Mostly implemented but with notable issues: `server/core/event_bus.py`, `server/config/config_manager.py`, `server/pipeline/orchestrator.py`, `server/api/gateway_server.py`, `tests/test_suite.py`
- Clearly mock or simplified logic: `server/pipeline/stt_handler.py`, `server/pipeline/llm_handler.py`, `server/pipeline/tts_handler.py`, `server/pipeline/fer_handler.py`, `server/pipeline/vad_handler.py`, parts of `server/core/logger.py`

## Highest Priority Flags

1. `server/api/gateway_server.py`: hardcoded Twilio credentials in source code.
2. `server/pipeline/vad_handler.py`: fallback path is ineffective if `numpy` is missing because the import happens at module load time.
3. `tests/test_suite.py`: websocket test can hide failures by catching broad exceptions and continuing.
4. `server/pipeline/tts_handler.py`: markdown says halt reset happens in `synthesize()`, but the code depends on outside reset logic.
