# VAD Handler

The Voice Activity Detector (VAD) Handler determines if incoming audio chunks contain active human speech or represent silence.

## Class Specification: `VADHandler`

### Functionality
- **`process(audio_chunk)`**:
  - Handles 16-bit PCM input data.
  - Normalizes values to a float range between `[-1.0, 1.0]`.
  - Calculates Root Mean Square (RMS) energy.
  - Compares RMS against the configured threshold to detect speech activity.
  - Falls back to a simplified average absolute deviation energy calculation if standard processing fails.
- **`run_unit_test()`**:
  - Validates detection accuracy using predefined silent and active audio chunks.
