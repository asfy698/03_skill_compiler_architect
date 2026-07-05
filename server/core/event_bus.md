# Event Bus

The Event Bus acts as a thread-safe, decoupled event-driven message broker for internal system coordination.

## Class Specification: `EventBus`

### Implementation Logic
- **Thread-Safety**: Protects subscriber lists using a re-entrant mutual exclusion lock (`threading.Lock`) to safely allow concurrent subscription and publishing.
- **Callback Routing**:
  - Automatically identifies whether a callback is a coroutine function (`asyncio.iscoroutinefunction`).
  - If a loop is active, schedules coroutines using `loop.create_task` and runs synchronous functions inside a thread pool (`loop.run_in_executor`) to prevent blocking the main asyncio event loop.
  - If no loop is active, runs coroutines synchronously via `asyncio.run` and calls synchronous functions directly.

### Main Event Topics
- `speech_response`: Emitted when the TTS handler finishes speech synthesis.
- `TOOL_CALL_MOTOR`: Emitted to actuate external robotic hardware when the LLM triggers a motor tool request.
- `EMERGENCY_HALT`: Emitted to immediately stop all system actions.
- `EVENT_USER_DISTRESSED`: Emitted when FER detects user distress (e.g. sadness).
- `EVENT_AUDIO_RECEIVED`: Emitted when the audio WebSocket receives raw PCM bytes.
