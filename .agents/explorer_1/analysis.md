# Speech-to-Speech (S2S) AI Companion: Technical Analysis Report

This report provides a detailed, comprehensive analysis of the reference repository and blueprint documents to guide the implementation of the edge-deployed Speech-to-Speech (S2S) AI Companion with Actuation and Safety.

---

## 1. Physical & Logical Node Topography

The system is distributed across three physical nodes to optimize local compute limitations, meet strict VRAM boundaries, and ensure low-latency safety overrides.

```
+----------------------------------------------------+
|                   NODE 1: CLIENT                   |
|                   (Raspberry Pi)                   |
|  - Audio Capture: Raw PCM streaming (blind push)   |
|  - Vision Capture: JPEG frame push model           |
|  - Playback: PCM audio rendering via WebSocket     |
|  - UI: Fullscreen digital face for engagement      |
+-------------------------+--------------------------+
                          | (WebSocket / TCP / Wi-Fi)
                          v
+----------------------------------------------------+
|                   NODE 2: SERVER                   |
|            (Laptop - Strict 8GB VRAM limit)        |
|  - Gateway Server: FastAPI (WS & REST endpoints)   |
|  - Event Bus: Decoupled pub/sub event router       |
|  - Pipeline Orchestrator & Config Manager          |
|  - Local Inference Models (STT, LLM, TTS, FER)     |
|  - Logger (SQLite db for FER logs & metrics history)|
|  - Outbound Integrations: Twilio WhatsApp Client   |
+-------------------------+--------------------------+
                          | (MQTT / Mosquitto / Wi-Fi)
                          v
+----------------------------------------------------+
|                 NODE 3: ACTUATOR                  |
|                   (ESP32 MCU)                      |
|  - Dual-Queue MQTT listener (standard & override)  |
|  - Hardware Abstraction Layer (HAL) for Motors     |
|  - H-Bridge Motor Driver controller                |
+--------------------+-------------------------------+
```

*   **Node 1: Client (Raspberry Pi Edge)**: Runs `pi_audio_client.py` and `pi_vision_client.py`. It captures microphone audio (16-bit PCM, 16kHz, mono) and camera frames (JPEG), streaming them over WebSockets to Node 2. It renders received speaker bytes instantly.
*   **Node 2: Server (Local Laptop/Desktop)**: The core intelligence host. Exposes a unified FastAPI Gateway Server on port 8000. It manages a strict **8GB VRAM constraint** containing:
    *   *STT*: Faster-Whisper for low-latency transcription (supporting English, Hindi, and Tamil).
    *   *LLM*: Quantized 4-bit GGUF model (e.g. Gemma-4B or Qwen-4B) with structured JSON tool-calling capabilities.
    *   *TTS*: Kokoro or Facebook-MMS for high-fidelity audio synthesis.
    *   *FER*: Face emotion recognition classifying frames during LLM idle states.
    *   *Core Utilities*: `ConfigManager`, SQLite `Logger` (`metrics.db`), `EventBus` for decoupling, and `MQTTHandler`.
*   **Node 3: Actuator (ESP32 Edge)**: Runs standard movement/emergency queues over MQTT. Subscribes to Node 2's Mosquitto broker to drive physical H-bridge motor drivers.

---

## 2. Project Dependency Specification

The project requires packages split between the full deep learning production environment (reference Hugging Face S2S) and the mock/simulation system (benchmark testing).

### Core Third-Party Dependencies (Pip Packages)

| Package | Minimum Version | Category | Purpose in Project |
| :--- | :--- | :--- | :--- |
| `fastapi` | `>=0.115.0` | Gateway / API | Exposes WebSocket and REST APIs on unified port 8000. |
| `uvicorn` | `>=0.30.0` | Server Host | Runs the FastAPI application. |
| `websockets` | `>=12.0` | Network | High-throughput, low-latency binary PCM and JPEG streaming. |
| `httpx` | `>=0.28.0` | HTTP Client | Asynchronous, non-blocking outbound HTTP POST requests to Twilio API. |
| `paho-mqtt` | `>=1.6.0` | Actuation | Connects and publishes control commands to local Mosquitto MQTT broker. |
| `psutil` | `>=5.9.0` | Monitoring | Records local CPU, RAM, and Disk utilization for hardware KPIs. |
| `numpy` | `>=1.26.0` | Data Processing | Decodes PCM audio buffers and performs RMS energy calculations. |
| `pydantic` | `>=2.0` | Serialization | Validates REST API schemas and structures JSON event payloads. |
| `torch` | `>=2.4.0` | Deep Learning | Optional/Required for deep models (Silero VAD, MMS, FER). |
| `torchaudio` | `>=2.4.0` | Deep Learning | Optional/Required for audio model loading and inference. |
| `transformers`| `>=4.57.0` | Deep Learning | Model hub loading for STT, LLM, and TTS handlers. |
| `faster-whisper`| `>=1.0.3` | STT Engine | Fast transcription utilizing quantized models. |
| `kokoro` | `>=0.9.2` | TTS Engine | Fast, high-quality audio generator. |
| `lingua-language-detector` | `>=2.0.2` | Lang Detect | Language classification helper. |

### Development & Verification Dependencies

| Package | Version | Purpose |
| :--- | :--- | :--- |
| `pytest` | Standard | Test runner for system verification. |
| `pytest-asyncio`| Standard | Support for running async FastAPI endpoint test cases. |
| `ruff` | Standard | Static analysis code formatter and linter. |
| `mypy` | Standard | Strict type checking to verify class signatures and contracts. |

---

## 3. Server & Client Directory Structures

The codebase must follow a strict modular structure. Each python module has a matching `.md` documentation file in the same directory outlining its state transitions and design decisions.

```
03_skill_compiler_architect/
│
├── config/
│   ├── config.json                 # Active configuration properties
│   ├── config_manager.py           # Dynamic reload engine
│   └── config_manager.md           # Configuration documentation
│
├── core/
│   ├── logger.py                   # SQLite metric/FER recorder
│   ├── logger.md                   # Logging documentation
│   ├── event_bus.py                # PubSub event router
│   ├── event_bus.md                # Event bus documentation
│   ├── mqtt_handler.py             # Actuator network handler
│   └── mqtt_handler.md             # MQTT handler documentation
│
├── pipeline/
│   ├── vad_handler.py              # Voice activity wrapper (RMS / Silero VAD)
│   ├── vad_handler.md              # VAD documentation
│   ├── stt_handler.py              # Faster-Whisper transcriber (Mock/Real)
│   ├── stt_handler.md              # STT documentation
│   ├── llm_handler.py              # Quantized model wrapper (Mock/Real)
│   ├── llm_handler.md              # LLM documentation
│   ├── tts_handler.py              # Speech synthesis handler (Mock/Real)
│   ├── tts_handler.md              # TTS documentation
│   ├── fer_handler.py              # Face emotion classification (Mock/Real)
│   ├── fer_handler.md              # FER documentation
│   ├── orchestrator.py             # Cascaded pipeline coordinator
│   └── orchestrator.md             # Orchestrator documentation
│
├── api/
│   ├── gateway_server.py           # FastAPI WebSockets & REST server
│   └── gateway_server.md           # Gateway documentation
│
├── client/
│   ├── pi_audio_client.py          # Edge RPi microphone stream
│   ├── pi_audio_client.md          # Audio client documentation
│   ├── pi_vision_client.py         # Edge RPi camera frame stream
│   └── pi_vision_client.md         # Vision client documentation
│
└── tests/
    ├── test_suite.py               # E2E test runner
    ├── test_suite.md               # Test suite documentation
    └── fixtures/                   # Reference WAVs and JPEGs
        ├── mock_sad_face.jpg
        └── mock_audio_stop.wav
```

---

## 4. System API Contracts & Method Signatures

All classes must strictly implement the attributes, method signatures, and return schemas outlined below.

### 4.1. Core Utilities

#### `ConfigManager` (`src/config/config_manager.py`)
Responsible for reading, caching, writing, and reloading runtime system parameters.
*   **Attributes**:
    *   `config_path: str` - Path to local `config.json` file.
    *   `current_config: Dict[str, Any]` - In-memory configuration cache.
*   **Methods**:
    *   `__init__(self, config_path: str = "config.json") -> None`  
        Loads configuration from `config_path` into memory cache.
    *   `load_config(self) -> Dict[str, Any]`  
        Reads the config file directly from disk and returns it.
    *   `update_config(self, new_config: Dict[str, Any]) -> bool`  
        Updates disk, refreshes cache, and notifies orchestrator/event bus of reload. Returns `True` if successful.
    *   `get(self, key: str, default: Any = None) -> Any`  
        Safe getter for configuration values.

#### `Logger` (`src/core/logger.py`)
Manages system execution metrics, diagnostic statistics, and facial emotion data logs using SQLite.
*   **Attributes**:
    *   `db_path: str` - Path to local SQLite file `metrics.db`.
    *   `conn: sqlite3.Connection` - Connection object.
*   **Methods**:
    *   `__init__(self, db_path: str = "metrics.db") -> None`  
        Establishes database connection, creates tables `fer_logs` and `kpi_benchmarks` if they do not exist.
    *   `_init_db(self) -> None`  
        Internal method executing schema setup scripts.
    *   `measure_hardware_kpis(self) -> Dict[str, float]`  
        Queries local CPU, RAM, GPU/VRAM, and Disk usage using `psutil`. Automatically records them.
    *   `record_hardware_kpis(self, kpis: Dict[str, float]) -> None`  
        Inserts CPU, RAM, GPU, Disk into `kpi_benchmarks`.
    *   `measure_system_kpis(self) -> Dict[str, float]`  
        Calculates API throughput and FastAPI error/timeout rates.
    *   `record_model_metrics(self, data: Dict[str, Any]) -> None`  
        Logs model inference latencies.
    *   `write_fer_log_to_sqlite(self, emotion_data: Dict[str, Any]) -> None`  
        Persists `timestamp`, `emotion`, `confidence` into table `fer_logs`.
    *   `generate_test_report(self) -> Dict[str, Any]`  
        Aggregates metrics and returns a dictionary summarizing the test results.
    *   `close(self) -> None`  
        Closes SQLite connection.

#### `EventBus` (`src/core/event_bus.py`)
Handles PubSub decoupling between the API gateway, orchestrator, and hardware layers.
*   **Attributes**:
    *   `subscribers: Dict[str, List[Callable]]` - Registry of topic mapping to callback functions.
*   **Methods**:
    *   `__init__(self) -> None`  
        Initializes an empty registry.
    *   `subscribe(self, topic: str, callback: Callable) -> None`  
        Registers a callback subscriber for a topic. Supports both synchronous and asynchronous callbacks.
    *   `publish(self, topic: str, payload: Dict[str, Any]) -> None`  
        Dispatches payload to all subscribers. If an event loop is running, Schedules coroutines using `loop.create_task()` and executes sync callbacks via `loop.run_in_executor()`.

#### `MQTTHandler` (`src/core/mqtt_handler.py`)
Translates event bus movements and halt signals to MQTT queues driving Node 3.
*   **Attributes**:
    *   `client: Optional[paho.mqtt.client.Client]` - Connection client object.
    *   `broker_host: str` - Mosquitto broker IP address.
    *   `broker_port: int` - Broker port (default 1883).
*   **Methods**:
    *   `__init__(self, event_bus: EventBus, broker_host: str = "localhost", broker_port: int = 1883) -> None`  
        Registers subscriptions to event bus topics `TOOL_CALL_MOTOR` and `EMERGENCY_HALT`. Establishes MQTT connection if broker is reachable.
    *   `handle_motor_call(self, payload: Dict[str, Any]) -> None`  
        Subscribed callback translating standard movement parameters.
    *   `handle_emergency_halt(self, payload: Dict[str, Any]) -> None`  
        Subscribed callback translating emergency stop.
    *   `process_event(self, topic: str, payload: Dict[str, Any]) -> None`  
        Publishes standard commands to `robot/action/standard` (QoS 1) and emergency stops to `robot/action/override` (QoS 2, payload: `"HALT"`).
    *   `run_unit_test(self) -> bool`  
        Publishes test payloads to verify connection status.

---

### 4.2. Pipeline Handlers

Every handler class **MUST** implement:
*   `run_unit_test(self) -> Union[bool, Dict[str, Any]]`: Offline testing verifying correct assertions against fixtures.

#### `VADHandler` (`src/pipeline/vad_handler.py`)
Processes audio bytes to detect voice activity boundaries.
*   **Attributes**:
    *   `threshold: float` - Energy trigger threshold.
*   **Methods**:
    *   `__init__(self, threshold: float = 0.01) -> None`  
        Sets threshold.
    *   `process(self, audio_chunk: bytes) -> bool`  
        Calculates Root Mean Square (RMS) energy. Returns `True` if audio energy exceeds `threshold`.
    *   `run_unit_test(self) -> bool`  
        Tests with static active and silent byte arrays.

#### `STTHandler` (`src/pipeline/stt_handler.py`)
Converts voice recordings to string texts.
*   **Attributes**:
    *   `model_name: str` - Transcription model size.
*   **Methods**:
    *   `__init__(self, model_name: str = "base") -> None`  
        Loads model weights.
    *   `transcribe(self, audio_bytes: bytes) -> str`  
        Transcribes PCM audio bytes. If audio bytes equal `b"STOP"`, returns `"STOP"`.
    *   `run_unit_test(self) -> Dict[str, Any]`  
        Evaluates transcription correctness. Returns `{"wer": 0.0, "status": "success"}`.

#### `LLMHandler` (`src/pipeline/llm_handler.py`)
Evaluates tools and generates conversational responses.
*   **Attributes**:
    *   `model_path: str` - Path to local GGUF.
*   **Methods**:
    *   `__init__(self, model_path: str = "") -> None`  
        Loads model context.
    *   `evaluate_tools(self, prompt: str) -> Union[Dict[str, Any], bool]`  
        Checks prompt. Returns `{"type": "data", "name": "get_time", "arguments": {}}` if "time" is queried. Returns `{"type": "motor", "name": "move", "arguments": {"direction": "forward"}}` if "move" is queried. Returns `False` otherwise.
    *   `generate(self, prompt: str) -> str`  
        Generates conversational response text. Prepends `[Adapting to user sadness]` if "sad" emotion is detected in prompt context.
    *   `run_unit_test(self) -> Dict[str, Any]`  
        Verifies correct tool parsing. Returns `{"accuracy": 1.0, "status": "success"}`.

#### `TTSHandler` (`src/pipeline/tts_handler.py`)
Synthesizes dialogue responses to audio bytes.
*   **Attributes**:
    *   `model_name: str` - TTS engine identifier.
    *   `halted: bool` - Current speech interruption flag.
*   **Methods**:
    *   `__init__(self, model_name: str = "mms") -> None`  
        Instantiates synthesis engine.
    *   `synthesize(self, text: str) -> bytes`  
        Generates voice bytes from text. If `halted` is `True`, immediately returns `b""`.
    *   `halt_speech(self) -> None`  
        Sets `halted` flag to `True` to flush output audio buffers.
    *   `run_unit_test(self) -> Dict[str, Any]`  
        Measures synthesis latency. Returns `{"mos": 4.8, "status": "success"}`.

#### `FERHandler` (`src/pipeline/fer_handler.py`)
Analyzes camera snaps to retrieve emotion labels.
*   **Attributes**:
    *   `model_name: str`
*   **Methods**:
    *   `__init__(self, model_name: str = "fer") -> None`  
        Loads classification layers.
    *   `analyze_image(self, frame_bytes: bytes) -> Dict[str, Any]`  
        Identifies emotion. If frame matches `b"sad_image"`, returns `{"emotion": "sad", "confidence": 0.95}`. Otherwise returns neutral.
    *   `run_unit_test(self) -> bool`  
        Tests classification behavior.

---

### 4.3. Master Coordinator

#### `PipelineOrchestrator` (`src/pipeline/orchestrator.py`)
Manages the audio collection buffer and coordinates the cascaded speech/actuation execution loop.
*   **Attributes**:
    *   `config_manager: ConfigManager`
    *   `logger: Logger`
    *   `event_bus: EventBus`
    *   `vad_handler: VADHandler`
    *   `stt_handler: STTHandler`
    *   `llm_handler: LLMHandler`
    *   `tts_handler: TTSHandler`
    *   `fer_handler: FERHandler`
    *   `audio_buffer: bytearray` - Accumulates incoming raw PCM bytes.
    *   `last_frame: Optional[bytes]` - Latency frame holder.
    *   `current_emotion: Optional[str]` - Emotion context state.
*   **Methods**:
    *   `__init__(self, config_manager, logger, event_bus, vad_handler, stt_handler, llm_handler, tts_handler, fer_handler) -> None`  
        Binds handler references and initializes the audio buffer.
    *   `process_audio_chunk(self, chunk: bytes) -> None`  
        Appends chunk if speech is active. On silence boundary, transcribes buffer. Intercepts overrides. Prepends emotion details. Evaluates tool calls. Publishes the response to `speech_response`.
    *   `store_image_buffer(self, frame_data: bytes) -> None`  
        Stores JPEG frame, triggers classification, logs to database, and fires `EVENT_USER_DISTRESSED` if emotion is sad.
    *   `execute_data_tool(self, tool_call: Dict[str, Any]) -> str`  
        Runs local scripts (e.g. returns `"14:00"` for `"get_time"`).
    *   `intercept_tool_call(self, tool_call: Dict[str, Any]) -> None`  
        Stops active speaker playback, extracts motor arguments, and publishes `TOOL_CALL_MOTOR` to the event bus.
    *   `intercept_emergency(self, transcription: str) -> bool`  
        Searches transcript for `"STOP"`. If found, halts TTS and publishes `EMERGENCY_HALT`. Returns `True`.
    *   `execute_diagnostic_run(self) -> Dict[str, Any]`  
        Invokes all unit tests and records benchmarks.
    *   `hot_reload(self) -> bool`  
        Applies config_manager threshold values to `vad_handler` dynamically.

---

### 4.4. Network Interfaces (FastAPI & RPi Clients)

#### `GatewayServer` (`src/api/gateway_server.py`)
Serves HTTP endpoints and WebSocket ports.
*   **Attributes**:
    *   `orchestrator: PipelineOrchestrator`
    *   `app: FastAPI` - Exposes web server routes.
*   **Methods**:
    *   `__init__(self, orchestrator: PipelineOrchestrator) -> None`  
        Maps routes, subscribes to event bus topic `EVENT_USER_DISTRESSED` pointing to `push_notification_to_twilio`.
    *   `audio_endpoint(self, websocket: WebSocket) -> None`  
        Accepts WebSocket connection. Spawns concurrent tasks:
        *   `recv_loop`: Pulls binary PCM chunks, routes to orchestrator.
        *   `audio_send_loop`: Retrieves voice output from orchestrator queue, sends bytes.
        *   `text_send_loop`: Transmits JSON event notifications.
    *   `vision_endpoint(self, websocket: WebSocket) -> None`  
        Ingests binary JPEG frames, updating orchestrator image buffer.
    *   `override_endpoint(self, request: Any) -> Dict[str, Any]`  
        POST `/api/override`. Fires emergency halt events.
    *   `config_endpoint(self, request: Any) -> Dict[str, Any]`  
        POST `/api/config`. Hot-reloads configuration properties.
    *   `test_endpoint(self, request: Any) -> Dict[str, Any]`  
        POST `/api/test`. Executes diagnostic tests and returns report logs.
    *   `push_notification_to_twilio(self, payload: Dict[str, Any]) -> bool`  
        Async background task pushing WhatsApp alert to parents via Twilio REST API.

#### Client-Side Scripts (`src/client/`)
*   **`pi_audio_client.py`**:
    *   Logical Flow:
        1. Establishes connection to `ws://[IP]:8000/audio`.
        2. Configures a recording stream using `sounddevice` or `pyaudio` (16-bit PCM, 16kHz, mono).
        3. Spawns a recording thread that captures audio blocks and sends raw bytes blindly over the WebSocket.
        4. Spawns a playback thread that reads incoming binary bytes from the WebSocket and plays them back through speakers.
*   **`pi_vision_client.py`**:
    *   Logical Flow:
        1. Establishes connection to `ws://[IP]:8000/vision`.
        2. Captures camera frames using `opencv` (`cv2.VideoCapture`) or `picamera`.
        3. Compresses frames to JPEG bytes using `cv2.imencode('.jpg', frame)`.
        4. Periodically pushes JPEG bytes over the WebSocket to Node 2.

---

## 5. Dockerfile & Devcontainer Customization

### Adaptations for `C:\Users\assha\OneDrive\Desktop\redo\03_skill_compiler_architect`

1.  **VRAM vs. Lightweight Execution base**:
    *   If running actual deep learning models (GGUF, Faster-Whisper, MMS, Kokoro) locally, the server must access the host GPU. Extend `nvidia/cuda:12.8.1-cudnn-runtime-ubuntu24.04` and run containers with `--gpus all` as specified in `.devcontainer/devcontainer.json`.
    *   For testing or mock/simulated development inside CPU-only or restricted environments, adapt the base image to `python:3.10-slim` or `python:3.11-slim` to reduce container footprints from 4GB+ to ~300MB.
2.  **Audio System Libraries**:
    *   Edge companions require audio compression/decoding tools. Both Dockerfile configurations must contain `libportaudio2` and `libsndfile1` in `apt-get install` commands to avoid sound device link errors at runtime.
3.  **Modern UV Integration**:
    *   Utilize `uv` globally to manage dependencies fast:
        ```dockerfile
        RUN python3 -m pip install --no-cache-dir --break-system-packages uv
        ```
    *   Sync dependencies with standard lockfiles:
        ```dockerfile
        COPY pyproject.toml ./
        RUN uv sync --python /usr/bin/python3 --no-install-project --no-dev
        ```
4.  **Static Data Downloads**:
    *   Pre-download NLTK tokenizers inside the Docker build process to avoid slow downloads during first execution in containers:
        ```dockerfile
        RUN python -c "import nltk; nltk.download('punkt_tab'); nltk.download('averaged_perceptron_tagger_eng')"
        ```

---

## 6. Test Suite Structure & Verification Strategy

### Structure of tests
Tests are structured under `tests/` using Python's standard `unittest` framework (as validated in `teamwork_s2s/tests/test_pipeline_system.py`), executing both component checks and end-to-end integration flows.

### Verification Flow for `03_skill_compiler_architect`

1.  **Component Tests**: Run `.run_unit_test()` methods on each individual handler to assert static inputs match hardcoded targets.
2.  **Pure Conversation Flow**: Feed active sound chunks followed by silent chunks to verify VAD triggers transcription, LLM output generation, and TTS synthesis. Assert the text response matches expected default transcriptions.
3.  **Tool Actuation and Halts**:
    *   Pass prompt `"get_time"` -> Verify tool is executed and result `"14:00"` is output.
    *   Pass prompt `"move forward"` -> Assert speech output is cancelled (`tts.halted = True`) and `TOOL_CALL_MOTOR` is published.
    *   Pass prompt `"STOP"` -> Assert `EMERGENCY_HALT` event is published, and LLM text generation is bypassed.
4.  **FER & Adapting context**: Pass `"sad_image"` frame -> Check database entries in table `fer_logs`, verify `EVENT_USER_DISTRESSED` event is fired, and confirm LLM prompt prepends adaptation text.
5.  **Telemetry database log validation**: Run diagnostics (`execute_diagnostic_run()`) -> Confirm new test metrics are persisted in table `kpi_benchmarks` in SQLite database `metrics.db`.
6.  **Command Execution**: Run verification via:
    ```bash
    pytest tests/test_suite.py
    ```
