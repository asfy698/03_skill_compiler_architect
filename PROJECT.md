# PROJECT — Speech-to-Speech System

## Overview
This document contains the master architecture, code layout, endpoints, event bus mappings, and class specifications for the Speech-to-Speech system.

## System Architecture
The system consists of two primary parts:
1. **FastAPI Gateway Server**: Running on the edge/local host, it orchestrates the audio and vision pipelines, exposes WebSocket and REST APIs, connects to MQTT brokers for hardware actuation, and dispatches external alerts via Twilio when user distress is detected.
2. **Raspberry Pi Clients**: Lightweight scripts running on edge hardware to stream audio (mic capture to WebSocket) and vision (camera frames to WebSocket).

```
+------------------+                   +-----------------------------------------------+
|  Pi Audio Client | --- (WS Audio) -> |                                               |
+------------------+                   |               FastAPI Gateway Server          |
                                       |                                               |
+------------------+                   |  +-----------------------------------------+  |
| Pi Vision Client | -- (WS Vision) -> |  |          Pipeline Orchestrator          |  |
+------------------+                   |  +-----------------------------------------+  |
                                       |         /       |           |          \      |
                                       |      [VAD]    [STT]       [LLM]       [TTS]   |
                                       |                 |           |          |      |
                                       |               [FER]       [Event]    [Logs]   |
                                       +-----------------------------------------------+
                                                         |           |          |
                                                     (MQTT)      (Twilio)    (SQLite)
                                                         v           v          v
                                                   Robot Motor   WhatsApp     metrics.db
```

## Code Layout
```
03_skill_compiler_architect/
├── client/
│   ├── pi_audio_client.py
│   ├── pi_audio_client.md
│   ├── pi_vision_client.py
│   └── pi_vision_client.md
├── server/
│   ├── api/
│   │   ├── gateway_server.py
│   │   └── gateway_server.md
│   ├── config/
│   │   ├── config.json
│   │   ├── config_manager.py
│   │   └── config_manager.md
│   ├── core/
│   │   ├── event_bus.py
│   │   ├── event_bus.md
│   │   ├── logger.py
│   │   ├── logger.md
│   │   ├── mqtt_handler.py
│   │   └── mqtt_handler.md
│   └── pipeline/
│       ├── fer_handler.py
│       ├── fer_handler.md
│       ├── llm_handler.py
│       ├── llm_handler.md
│       ├── orchestrator.py
│       ├── orchestrator.md
│       ├── stt_handler.py
│       ├── stt_handler.md
│       ├── tts_handler.py
│       ├── tts_handler.md
│       ├── vad_handler.py
│       └── vad_handler.md
├── tests/
│   ├── fixtures/
│   │   ├── mock_audio_stop.wav
│   │   └── mock_sad_face.jpg
│   ├── test_suite.py
│   └── test_suite.md
├── PROJECT.md
├── pyproject.toml
├── Dockerfile
├── future.md
├── run.md
└── COMMS_AGENTS/
    └── agent_log_summary.md
```

## Endpoints

### REST API Endpoints
- `POST /api/override`: Triggers an emergency stop override on the orchestrator, immediately stopping TTS speech and publishing the emergency halt MQTT command.
- `POST /api/config`: Dynamically updates the runtime configuration parameters and triggers a dynamic hot reload.
- `POST /api/test`: Triggers a comprehensive diagnostic verification run.

### WebSocket Endpoints
- `WS /audio`: Accepts continuous raw binary PCM audio stream, runs VAD segmenting, transcribes text, evaluates tools, generates responses, and streams back synthesized audio responses.
- `WS /vision`: Consumes continuous JPEG image frames and processes them via the FER pipeline.

## Event Bus Mappings
- **Topic `speech_response`**: Published by `PipelineOrchestrator` when a synthesized speech response is ready. Gateway Server forwards it to the WS client.
- **Topic `TOOL_CALL_MOTOR`**: Published by `PipelineOrchestrator` on LLM tool command. MQTT Handler translates it to topic `robot/action/standard` (QoS 1).
- **Topic `EMERGENCY_HALT`**: Published by `PipelineOrchestrator` or Gateway Server override. MQTT Handler translates it to topic `robot/action/override` (QoS 2).
- **Topic `EVENT_USER_DISTRESSED`**: Published by `PipelineOrchestrator` when FER detects a distress/sad emotion. Gateway Server translates it into a Twilio WhatsApp/SMS alert.

## Class Specifications
- **`ConfigManager`**: Reads, writes, and validates properties in `config.json`.
- **`Logger`**: Writes telemetry logs, system benchmarks, model KPIs, and emotion logs to `metrics.db` SQLite tables.
- **`EventBus`**: Synchronously or asynchronously routes events between components.
- **`MQTTHandler`**: Manages remote broker connections and maps topics/QoS.
- **`VADHandler`**: Uses RMS energy calculations to segment active speech.
- **`STTHandler`**: Translates PCM bytes or test text payloads to strings.
- **`LLMHandler`**: Extracts JSON tool commands or generates conversational responses with emotion adaptation.
- **`TTSHandler`**: Synthesizes responses to output streams (with halt capability).
- **`FERHandler`**: Classifies facial expressions from raw frame buffers.
- **`PipelineOrchestrator`**: Master coordinator tying handlers and state together.
- **`GatewayServer`**: Web framework wrapper hosting endpoints and routing connections.
