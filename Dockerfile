# Production/Mock container definition
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Install system dependencies for audio and build
RUN apt-get update && apt-get install -y --no-install-recommends \
    libportaudio2 \
    libsndfile1 \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy dependency definition
COPY pyproject.toml /app/

# Install dependencies using pip
RUN pip install --no-cache-dir hatchling && pip install --no-cache-dir .

# Copy source code and files
COPY server/ /app/server/
COPY client/ /app/client/
COPY tests/ /app/tests/
COPY PROJECT.md /app/

# Expose Gateway Server ports
EXPOSE 8000

# Default command to run Gateway Server
CMD ["python", "-c", "import uvicorn; from server.api.gateway_server import GatewayServer; from server.pipeline.orchestrator import PipelineOrchestrator; from server.config.config_manager import ConfigManager; from server.core.logger import Logger; from server.core.event_bus import EventBus; from server.pipeline.vad_handler import VADHandler; from server.pipeline.stt_handler import STTHandler; from server.pipeline.llm_handler import LLMHandler; from server.pipeline.tts_handler import TTSHandler; from server.pipeline.fer_handler import FERHandler; cm = ConfigManager('server/config/config.json'); log = Logger(); eb = EventBus(); orchestrator = PipelineOrchestrator(cm, log, eb, VADHandler(), STTHandler(), LLMHandler(), TTSHandler(), FERHandler()); server = GatewayServer(orchestrator); uvicorn.run(server.app, host='0.0.0.0', port=8000)"]
