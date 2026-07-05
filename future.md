# Future Enhancements & Feasibility Analysis

This document evaluates the feasibility, limitations, and architectural impact of integrating several advanced features into the Speech-to-Speech system.

---

## 1. Threading with IPC Queue
- **Feasibility**: High (Fully Feasible).
- **Analysis**:
  - Python's Global Interpreter Lock (GIL) limits CPU-bound parallel execution in a single process. However, offloading blocking I/O tasks (such as socket reading/writing and device streaming) to background threads using `queue.Queue` or `asyncio.Queue` is standard practice.
  - Using an IPC queue (e.g. `multiprocessing.Queue` or a shared memory queue like `mpire`) would allow bypassing the GIL for CPU-heavy tasks like audio preprocessing, deep-learning based VAD, and model inference, by separating them into distinct OS processes.
- **Recommendation**: Implement process-based IPC queues for the pipeline handlers (STT, LLM, TTS, FER) and run the socket server in the primary process.

---

## 2. Silero VAD
- **Feasibility**: High (Highly Recommended).
- **Analysis**:
  - The current mock/RMS VAD is vulnerable to ambient noise. Silero VAD is an ONNX-optimized deep learning model designed specifically for Voice Activity Detection.
  - It runs efficiently on low-resource edge devices (like Raspberry Pi 4/5) with typical CPU latencies under 10ms per 30ms audio frame.
  - Integrating Silero VAD requires adding `onnxruntime` to dependencies.
- **Recommendation**: Deploy Silero VAD via ONNX runtime, operating on a rolling 30ms (512 samples at 16kHz) buffer.

---

## 3. Driver Sharing
- **Feasibility**: Moderate.
- **Analysis**:
  - The system separates audio and vision streaming into different processes or clients (`pi_audio_client.py` and `pi_vision_client.py`).
  - Accessing the same physical capture hardware (e.g., a camera module that captures both audio via HDMI/USB and video frames) from two independent python scripts can lead to device lock contention.
  - Linux drivers (`ALSA` for audio and `V4L2` for video) usually enforce single-open locks unless a middleware driver server (like `GStreamer`, `PipeWire`, or `FFmpeg`) multiplexes the streams.
- **Recommendation**: Use a unified media framework client (e.g., a single GStreamer pipeline) to capture and demux both streams before sending them over their respective WebSockets.

---

## 4. Sharding
- **Feasibility**: Moderate.
- **Analysis**:
  - Pipeline sharding divides model execution across multiple nodes. For instance, executing STT on Node A, LLM on Node B, and TTS on Node C.
  - Network overhead (serialization, network latency) between stages must be kept under 50ms to maintain real-time conversational feel (overall target latency < 1.0s).
- **Recommendation**: Implement pipeline sharding using a fast RPC framework (like gRPC over HTTP/2) rather than standard JSON-REST APIs to minimize serialization overhead.

---

## 5. SLAD Memory Sharding by PR File Match Pointers
- **Feasibility**: Low to Moderate.
- **Analysis**:
  - Static Localized Memory Sharding (SLAD) matching file pointers utilizes file-match hashes/signatures to locate and reuse model layers or weights cached in system RAM.
  - This avoids duplicate memory allocation when running multiple model instances (e.g. multi-tenant pipelines).
  - Python's high-level memory model makes low-level pointer sharing difficult without C-bindings (such as `mmap` or shared CUDA context handles).
- **Recommendation**: Leverage shared model servers (such as Triton Inference Server or vLLM) that naturally support shared memory mappings and page attention/KV-cache sharding out of the box.

---

## 6. Store Epoch
- **Feasibility**: High.
- **Analysis**:
  - Recording state epochs enables system fault-tolerance and session resume.
  - Persisting pipeline conversation context (LLM state, session tokens, current emotion, VAD rolling energy averages) to SQLite or Redis at regular boundaries allows a warm restart in case of a service crash.
- **Recommendation**: Save session state objects serialized as JSON to the SQLite `kpi_benchmarks` db at each turn boundary.

---

## 7. WebRTC Integration
- **Feasibility**: High.
- **Analysis**:
  - WebSocket suffers from TCP head-of-line blocking and lack of built-in network adaptation, making it sub-optimal for real-time media streams over unstable Wi-Fi connections.
  - WebRTC (using the `aiortc` Python library) operates over UDP, supports packet-loss concealment, auto-negotiates audio/video codecs, and implements jitter buffers natively.
- **Recommendation**: Transition from WebSockets to WebRTC peer connections using a signaling API channel.
