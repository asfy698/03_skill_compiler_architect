# Gateway Server

The Gateway Server serves as the entry point for the speech-to-speech system, providing WebSocket endpoints for hardware data streams and REST API endpoints for administration.

## Class Specification: `GatewayServer`

### REST Endpoints
- **POST `/api/override`**: Manually publishes `EMERGENCY_HALT` events to the Event Bus to immediately interrupt system execution and stop speech/motor streams.
- **POST `/api/config`**: Accepts runtime configuration JSON and updates parameters via the `ConfigManager`, triggering hot reloads on components (such as updating VAD threshold).
- **POST `/api/test`**: Executes diagnostic checks on system modules (STT, LLM, TTS, VAD, FER) and returns aggregated performance metrics.

### WebSocket Endpoints
- **WS `/audio`**: Dual-stream WebSocket that reads incoming audio chunks from Pi clients, offloads chunk processing to the thread executor pool of `PipelineOrchestrator`, and streams synthesized TTS responses back to the client.
- **WS `/vision`**: Consumes continuous JPEG vision frames, saving them to a local image buffer for emotion analysis.

### Distress Notification Integration
- Subscribes to the `EVENT_USER_DISTRESSED` topic on the Event Bus.
- When triggered, it makes an asynchronous HTTP POST request to the Twilio REST API to dispatch a distress alert notification (WhatsApp or SMS) to the configured target phone number.
