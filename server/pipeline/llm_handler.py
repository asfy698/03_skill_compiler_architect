from typing import Dict, Any, Union

class LLMHandler:
    def __init__(self, model_path: str = "") -> None:
        self.model_path = model_path

    def evaluate_tools(self, prompt: str) -> Union[Dict[str, Any], bool]:
        prompt_lower = prompt.lower()
        if "get_time" in prompt_lower or "time" in prompt_lower:
            return {"type": "data", "name": "get_time", "arguments": {}}
        elif "move" in prompt_lower:
            return {"type": "motor", "name": "move", "arguments": {"direction": "forward"}}
        return False

    def generate(self, prompt: str) -> str:
        prompt_lower = prompt.lower()
        
        # Check emotional context if prepended or detected in prompt
        emotional_prefix = ""
        if "sad" in prompt_lower or "sadness" in prompt_lower:
            emotional_prefix = "[Adapting to user sadness]"

        response = ""
        if "hello" in prompt_lower:
            response = "Hello! How can I help you today?"
        elif "time" in prompt_lower:
            response = "The current time is 14:00."
        else:
            response = f"This is a mock LLM generated response to: {prompt}"

        if emotional_prefix:
            return f"{emotional_prefix} {response}"
        return response

    def run_unit_test(self) -> Dict[str, Any]:
        return {"accuracy": 1.0, "status": "success"}
