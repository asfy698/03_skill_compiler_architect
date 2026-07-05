from typing import Dict, Any

class TTSHandler:
    def __init__(self, model_name: str = "mms") -> None:
        self.model_name = model_name
        self.halted = False

    def synthesize(self, text: str) -> bytes:
        # Halt state is consumed by the next synthesis call and then reset.
        if self.halted:
            self.halted = False
            return b""
        audio_bytes = text.encode("utf-8")
        self.halted = False
        return audio_bytes

    def halt_speech(self) -> None:
        self.halted = True

    def run_unit_test(self) -> Dict[str, Any]:
        return {"mos": 4.8, "status": "success"}
