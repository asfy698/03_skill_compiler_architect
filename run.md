# Run Instructions

This document provides guide instructions on installing the project dependencies and executing the server and client applications.

---

## Prerequisites
It is recommended to use the `uv` tool (fast Python package installer and manager).

---

## 1. Install Dependencies
Run the following command in the project root directory to install all dependencies defined in `pyproject.toml`:

```bash
# Using uv to install dependencies in the current environment
uv pip install -e .
```

Alternatively, if you want to create a new virtual environment and install all packages:
```bash
# Create a virtual environment
uv venv

# Activate virtual environment
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On Windows (CMD):
.venv\Scripts\activate.bat
# On Linux/macOS:
source .venv/bin/activate

# Install package and dependencies
uv pip install -e .
```

---

## 2. Run the Gateway Server
Start the Gateway Server by running:

```bash
# Run server using python module syntax (assuming you have a run launcher, or direct execution)
# To run gateway server directly:
python -c "import uvicorn; from server.api.gateway_server import GatewayServer; from server.pipeline.orchestrator import PipelineOrchestrator; from server.config.config_manager import ConfigManager; from server.core.logger import Logger; from server.core.event_bus import EventBus; from server.pipeline.vad_handler import VADHandler; from server.pipeline.stt_handler import STTHandler; from server.pipeline.llm_handler import LLMHandler; from server.pipeline.tts_handler import TTSHandler; from server.pipeline.fer_handler import FERHandler; cm = ConfigManager('server/config/config.json'); log = Logger(); eb = EventBus(); orchestrator = PipelineOrchestrator(cm, log, eb, VADHandler(), STTHandler(), LLMHandler(), TTSHandler(), FERHandler()); server = GatewayServer(orchestrator); uvicorn.run(server.app, host='0.0.0.0', port=8000)"
```

Alternatively, you can write a short launcher script or run it directly.

---

## 3. Run the Clients

### Audio Client
Run the Pi Audio Client:
```bash
# Simulated mock audio mode (no sounddevice package needed)
python client/pi_audio_client.py --mock

# Real audio mode (requires microphone access and sounddevice installed)
python client/pi_audio_client.py
```

### Vision Client
Run the Pi Vision Client:
```bash
# Simulated mock vision mode (sends neutral/sad frames periodically without camera)
python client/pi_vision_client.py --mock --emotion sad

# Real vision mode (requires a camera and opencv-python installed)
python client/pi_vision_client.py
```

---

## 4. Run the Test Suite
Run the unit test suite to verify the whole system correctness:
```bash
pytest tests/test_suite.py
```
