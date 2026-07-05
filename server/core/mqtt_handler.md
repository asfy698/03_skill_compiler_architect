# MQTT Handler

The MQTT Handler connects the software pipeline to physical robot hardware control topics, converting internal events into remote commands.

## Class Specification: `MQTTHandler`

### Event Routing Mapping
- **`TOOL_CALL_MOTOR`** $\rightarrow$ Publish to `robot/action/standard` (QoS 1) for normal robotic actuation.
- **`EMERGENCY_HALT`** $\rightarrow$ Publish to `robot/action/override` (QoS 2) to command immediate halts.

### Implementation Features
- **Paho MQTT Integration**: Leverages `paho-mqtt` version 1.x or 2.x API formats.
- **Simulation Mode**: Fallback automatically to log events to local output if the MQTT broker is unavailable.
- **Testing Routine**: Includes a built-in diagnostic test sequence (`run_unit_test`) to verify queue routing.
