# TTS Handler

The Text-to-Speech (TTS) Handler synthesizes conversational text responses into playable audio bytes.

## Class Specification: `TTSHandler`

### Functionality
- **`synthesize(text)`**:
  - Resets the internal halt state indicator.
  - Converts text responses to raw bytes (retaining string content as UTF-8 for easy client playback logging and assertions in testing).
  - Returns empty bytes if the output has been halted mid-process.
- **`halt_speech()`**:
  - Sets an internal flag to stop the active audio output stream immediately.
- **`run_unit_test()`**:
  - Validates component status and returns quality estimations (MOS score).
