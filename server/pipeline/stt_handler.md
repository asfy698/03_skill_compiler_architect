# STT Handler

The Speech-to-Text (STT) Handler transcribes raw PCM audio data into text.

## Class Specification: `STTHandler`

### Functionality
- **`transcribe(audio_data)`**:
  - Checks if the input is `b"STOP"` $\rightarrow$ returns `"STOP"` (triggering emergency override).
  - Tries to decode UTF-8 directly (supporting programmatic/text-based client testing).
  - Falls back to a mock default transcription if raw binary PCM data is received.
- **`run_unit_test()`**:
  - Validates component execution metrics (Word Error Rate and Character Error Rate values).
