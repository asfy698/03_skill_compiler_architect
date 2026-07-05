# LLM Handler

The Large Language Model (LLM) Handler manages user intent analysis, tool calling logic, and conversational text generation.

## Class Specification: `LLMHandler`

### Functionality
- **`evaluate_tools(prompt)`**:
  - Parses text inputs to identify required external function calls.
  - Matches `"get_time"` or `"time"` keywords $\rightarrow$ returns a data retrieval tool call specification.
  - Matches `"move"` keyword $\rightarrow$ returns a motor actuation tool call specification.
  - Returns `False` if no tools are required.
- **`generate(text_prompt)`**:
  - Produces conversational responses to user input.
  - Checks if distress markers exist in the prompt (e.g. `"Emotional state: sad"`). If found, adapts responses by prepending emotional acknowledgement tags like `"[Adapting to user sadness] "`.
- **`run_unit_test()`**:
  - Runs accuracy checks and returns diagnostic status.
