# Test Suite

The Test Suite provides comprehensive integration and unit tests for the server pipeline.

## Test Components

### `test_handler_units`
- Verifies that all individual handlers (VAD, STT, LLM, TTS, FER) perform correct self-diagnostics.

### `test_pure_conversation_flow`
- Feeds an active chunk followed by a silent chunk to the orchestrator to verify speech boundary detection, transcription processing, LLM generation, and event publication.

### `test_data_retrieval_tool_call_flow`
- Exercises keyword extraction for tools (`"get_time"`), executes the data retrieval mock, injects the result back, and asserts that the final speech output matches the retrieved data.

### `test_motor_tool_actuation_flow`
- Tests the robotic tool calling trigger (`"move"`), asserting that active speech is halted and a message is published to the motor queue.

### `test_emergency_stop_override_flow`
- Asserts that speaking `"STOP"` immediately intercepts processing, triggers emergency halt events, and bypasses text generation entirely.

### `test_emotion_adaptation_flow`
- Evaluates distress triggers. Stores `b"sad_image"`, asserts that the distress event is published, SQLite databases log the emotion classification, and subsequent prompts have distress context prepended.

### `test_diagnostic_run`
- Verifies overall diagnostic runs.

### `test_hot_reload`
- Validates updating dynamic thresholds dynamically without restarts.
