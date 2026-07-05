# Logger

The Logger handles metrics tracking, diagnostic benchmarking, and system state auditing using a local SQLite database.

## Class Specification: `Logger`

### SQLite Database Layout
- **`fer_logs`**: Logs facial emotion recognition events (`timestamp`, `emotion`, `confidence`).
- **`kpi_benchmarks`**: Records hardware usage statistics (`cpu_percent`, `ram_percent`, `gpu_percent`, `disk_percent`, `network_bytes_sent`, `network_bytes_recv`) and system KPIs (`active_requests`, `concurrency`, `queue_lengths`, `latency`).
- **`model_metrics`**: Logs model-specific metrics such as STT confidence/RTF, LLM TTFT/TPS, and TTS characters per second (CPS).
- **`test_reports`**: Logs offline diagnostic run reports.

### Features
- **Connection Lifecycle Management**: Exposes a `db_connection` context manager that handles SQLite connection caching, commits transactions on success, and executes rollbacks on error.
- **Hardware Telemetry Retrieval**: Imports `psutil` if available to dynamically query CPU, RAM, Disk, and Network usage.
- **Analytical Aggregation**: Analyzes database records to calculate averages for Word Error Rate (WER), Character Error Rate (CER), Mean Opinion Score (MOS), and general quality metrics.
