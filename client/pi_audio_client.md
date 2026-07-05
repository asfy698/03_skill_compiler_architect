# Pi Audio Client

The Pi Audio Client module manages the capture and streaming of real-time PCM audio from a Raspberry Pi (or simulation) to the FastAPI Gateway Server over WebSockets.

## Component Design

### Audio Capture Stream
- **Library**: Uses the `sounddevice` library for recording audio frames.
- **Format**: Captures 16-bit, 16kHz, mono PCM audio.
- **Asynchronous Queue**: Uses `asyncio.Queue` to thread-safely pass audio buffer chunks from the sounddevice stream callback to the main websocket transmission loop.

### Fallback/Simulated Mode
- **Status Logging**: Automatically detects if `sounddevice` or `numpy` is missing.
- **Simulated Utterances**: Periodically sends predefined word buffers (e.g., `"hello"`, `"time"`, `"STOP"`) followed by a silent chunk (`b"\x00"`) to simulate speech and trigger VAD transitions on the server.
- **Interactive Flags**: Allows forcing mock mode with `--mock` or sending a single test message with `--send-msg`.

### Response Processing
- Receives bidirectional websocket text/audio response blocks from the Gateway Server.
- Outputs status log results to the console or plays audio using `sounddevice` when available.

## Command Line Arguments
- `--server`: WebSocket URL (default: `ws://localhost:8000/audio`)
- `--mock`: Force simulation mode
- `--send-msg`: Send a single test string and exit
