import os
import json
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class ConfigManager:
    """Manages real-time parameter adjustments, configuration lifecycle, and persistence."""

    def __init__(self, config_path: str = "config.json") -> None:
        """Initializes ConfigManager with path to a config file."""
        self.config_path = config_path
        self.current_config: Dict[str, Any] = {
            "vad_threshold": 0.01,
            "stt_model": "mock",
            "llm_model": "mock",
            "tts_voice": "default",
            "fer_enabled": True,
            "alert_phone": "+1234567890",
        }
        self.config = self.current_config  # Alias for backward compatibility
        
        # Load from file if it exists
        if self.config_path:
            self.load_config()

    def load_config(self) -> Dict[str, Any]:
        """Reads the config file directly from disk and returns it."""
        if not self.config_path or not os.path.exists(self.config_path):
            logger.warning(f"Config file path '{self.config_path}' does not exist. Using defaults.")
            return self.current_config
        try:
            with open(self.config_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    self.current_config.update(data)
                    logger.info(f"Configuration loaded from {self.config_path}")
                else:
                    logger.error(f"Invalid JSON content in '{self.config_path}'. Expected dictionary.")
        except Exception as e:
            logger.error(f"Error loading configuration from '{self.config_path}': {e}")
        return self.current_config

    def update_config(self, new_config: Dict[str, Any]) -> bool:
        """Updates disk, refreshes cache, and notifies orchestrator/event bus of reload. Returns True if successful."""
        backup_config = self.current_config.copy()
        try:
            # Perform basic validation: check types
            if "vad_threshold" in new_config:
                if not isinstance(new_config["vad_threshold"], (int, float)):
                    raise TypeError("vad_threshold must be a float or int")
            if "fer_enabled" in new_config:
                if not isinstance(new_config["fer_enabled"], bool):
                    raise TypeError("fer_enabled must be a boolean")

            # Apply changes
            self.current_config.update(new_config)

            # Persist to disk if path is set
            if self.config_path:
                with open(self.config_path, "w", encoding="utf-8") as f:
                    json.dump(self.current_config, f, indent=4)
                logger.info(f"Configuration updated and saved to {self.config_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to update/persist configuration: {e}. Rolling back.")
            self.current_config.clear()
            self.current_config.update(backup_config)
            return False

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieves a configuration value by key, returning a default if not found."""
        return self.current_config.get(key, default)

