# Config Manager

The Config Manager handles application configuration initialization, updates, and persistence across system restarts.

## Class Specification: `ConfigManager`

### Responsibilities
- **Default Settings**: Initializes parameters (e.g., `vad_threshold`, model configs, and alert contacts).
- **JSON Persistence**: Reads settings from a JSON file (e.g., `config.json`) and persists run-time adjustments dynamically to disk.
- **Transactional Updates**: Validates config updates against schema types (e.g., ensuring `vad_threshold` is float/int, `fer_enabled` is bool) and implements rollbacks if the validation or persistence fails.
- **Dynamic Retrieval**: Exposes configuration keys using a safe fallback-enabled `get()` API.

### Configuration Schema
```json
{
    "vad_threshold": 0.01,
    "stt_model": "mock",
    "llm_model": "mock",
    "tts_voice": "default",
    "fer_enabled": true,
    "alert_phone": "+1234567890"
}
```
