# Pi Vision Client

The Pi Vision Client captures camera frames from the Raspberry Pi and streams them to the server for real-time Facial Emotion Recognition (FER).

## Component Design

### Frame Capture & Compression
- **Library**: Employs `opencv-python` (`cv2`) for local camera capture.
- **Encoding**: Compresses captured video frames to JPEG bytearrays before transmission.
- **Streaming Loop**: Periodically sends JPEG frames over a WebSocket connection to the Gateway Server.

### Mock/Simulation Mode
- Gracefully handles missing `cv2` or camera hardware by sending mock frame indicators.
- Supported mock events:
  - `"neutral_image"`: Simulates a user with neutral facial expression.
  - `"sad_image"`: Simulates a user with a distressed/sad facial expression to test the distress warning and prompt adaptation flow.
- Simulates frame rate limits using customizable intervals.

## Command Line Arguments
- `--server`: WebSocket URL (default: `ws://localhost:8000/vision`)
- `--mock`: Force simulated mock vision frames
- `--interval`: Delay between frame transmissions in seconds (default: `2.0`)
- `--emotion`: Simulated emotion for mock frames (`neutral` or `sad`)
