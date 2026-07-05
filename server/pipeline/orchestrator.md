# Pipeline Orchestrator

The Pipeline Orchestrator acts as the central coordinator of the speech-to-speech processing pipeline.

## Class Specification: `PipelineOrchestrator`

### Pipeline Workflow
1. **Audio Ingestion**: Receives PCM chunks, checks voice activity via `VADHandler`, and accumulates speech blocks in an internal buffer.
2. **Utterance Segmentation**: On detecting a VAD silence transition (indicating the user finished speaking), reads the full buffer, passes it to the `STTHandler` for transcription, and clears the buffer.
3. **Emergency Interception**: Pre-empts any LLM inference if the transcription matches `"STOP"` by halting speech output and publishing an `EMERGENCY_HALT` event.
4. **Intent Evaluation**: Evaluates transcription text for tool calls using `LLMHandler`.
   - **Data Tool**: Executes the tool (e.g. returns `"14:00"`), appends results to the prompt, generates a response, synthesizes audio via `TTSHandler`, and publishes a `speech_response` event.
   - **Motor Tool**: Halts active speech streams, publishes the movement parameters to the standard MQTT queue, and bypasses text generation.
   - **Normal Conversational Response**: Generates response text, synthesizes TTS bytes, and publishes the result.

### Image & Emotion Integration
- **`store_image_buffer(frame_bytes)`**: Invokes the `FERHandler` to analyze facial expressions. Saves logs in the database. If distress (`sad`) is detected, updates the state tracker and publishes an `EVENT_USER_DISTRESSED` warning to invoke external notifications.
- Prepends the active emotion string to subsequent conversational inputs to dynamically adjust response tone.

### Dynamic Management
- **`hot_reload()`**: Updates the `VADHandler` energy threshold dynamically from `ConfigManager` configuration values.
- **`execute_diagnostic_run()`**: Triggers self-test sequences across all handlers and publishes results.
