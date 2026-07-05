# FER Handler

The Facial Emotion Recognition (FER) Handler analyzes camera frames to classify user expressions.

## Class Specification: `FERHandler`

### Functionality
- **`analyze_image(frame_bytes)`**:
  - Validates frames against mock triggers.
  - Matches `b"sad_image"` to return a high-confidence distress result (`"sad"`, confidence `0.95`).
  - Otherwise, returns a default `"neutral"` state (confidence `0.85`).
- **`run_unit_test()`**:
  - Confirms component liveness.
