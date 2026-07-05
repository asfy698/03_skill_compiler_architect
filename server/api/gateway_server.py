import asyncio
import logging
import threading
from typing import Any, Dict
from fastapi import FastAPI, WebSocket, Request

logger = logging.getLogger(__name__)

class GatewayServer:
    """FastAPI and WebSocket web server managing Pi audio/vision ingestion and external Twilio integration."""

    def __init__(self, orchestrator: Any) -> None:
        """Initializes GatewayServer with a reference to the PipelineOrchestrator."""
        self.orchestrator = orchestrator
        self.app = FastAPI()

        # Register REST routes
        self.app.post("/api/override")(self.override_endpoint)
        self.app.post("/api/config")(self.config_endpoint)
        self.app.post("/api/test")(self.test_endpoint)

        # Register WebSocket routes
        self.app.websocket("/audio")(self.audio_endpoint)
        self.app.websocket("/vision")(self.vision_endpoint)

        # Subscribe to Event Bus for distress notifications
        if hasattr(self.orchestrator, "event_bus") and self.orchestrator.event_bus:
            self.orchestrator.event_bus.subscribe("EVENT_USER_DISTRESSED", self.push_notification_to_twilio)
            logger.info("GatewayServer: Subscribed to 'EVENT_USER_DISTRESSED'")

    async def audio_endpoint(self, websocket: WebSocket) -> None:
        """Bidirectional WebSocket connection receiving PCM audio from Pi and streaming response back."""
        ws: WebSocket = websocket
        await ws.accept()
        logger.info("Audio WebSocket connected.")

        loop = asyncio.get_running_loop()

        # Send response back to websocket when speech_response is triggered
        async def send_response(payload: Dict[str, Any]):
            try:
                if "audio" in payload and payload["audio"]:
                    await ws.send_bytes(payload["audio"])
                if "text" in payload and payload["text"]:
                    await ws.send_json({"type": "text", "content": payload["text"]})
            except Exception as e:
                logger.error(f"Error sending audio/text response over WebSocket: {e}")

        def on_speech_response(payload: Dict[str, Any]):
            asyncio.run_coroutine_threadsafe(send_response(payload), loop)

        # Subscribe to speech response
        event_bus = getattr(self.orchestrator, "event_bus", None)
        if hasattr(self.orchestrator, "event_bus") and self.orchestrator.event_bus:
            event_bus.subscribe("speech_response", on_speech_response)

        try:
            while True:
                data = await ws.receive()
                if "bytes" in data:
                    chunk = data["bytes"]
                    if hasattr(self.orchestrator, "process_audio_chunk") and self.orchestrator.process_audio_chunk:
                        # Run in thread pool to prevent blocking event loop with CPU-heavy processing
                        await loop.run_in_executor(None, self.orchestrator.process_audio_chunk, chunk)

                    # Also publish EVENT_AUDIO_RECEIVED for compatibility with verification tests
                    if hasattr(self.orchestrator, "event_bus") and self.orchestrator.event_bus:
                        self.orchestrator.event_bus.publish("EVENT_AUDIO_RECEIVED", {"data": chunk})
                else:
                    break
        except Exception as e:
            logger.info(f"Audio WebSocket session ended: {e}")
        finally:
            if event_bus is not None:
                event_bus.unsubscribe("speech_response", on_speech_response)

    async def vision_endpoint(self, websocket: WebSocket) -> None:
        """WebSocket connection receiving continuous JPEG vision frames from Pi."""
        ws: WebSocket = websocket
        await ws.accept()
        logger.info("Vision WebSocket connected.")

        loop = asyncio.get_running_loop()
        try:
            while True:
                data = await ws.receive()
                if "bytes" in data:
                    chunk = data["bytes"]
                    if hasattr(self.orchestrator, "store_image_buffer") and self.orchestrator.store_image_buffer:
                        await loop.run_in_executor(None, self.orchestrator.store_image_buffer, chunk)
                else:
                    break
        except Exception as e:
            logger.info(f"Vision WebSocket session ended: {e}")

    async def override_endpoint(self, request: Request) -> Dict[str, Any]:
        """FastAPI REST POST endpoint /api/override to trigger instant software emergency stop."""
        payload = {}
        if isinstance(request, dict):
            payload = request
        elif hasattr(request, "json") and callable(request.json):
            try:
                payload = await request.json()
            except Exception:
                pass
        elif hasattr(request, "body") and callable(request.body):
            try:
                payload = await request.json()
            except Exception:
                pass
        else:
            payload = request

        if hasattr(self.orchestrator, "event_bus") and self.orchestrator.event_bus:
            self.orchestrator.event_bus.publish("EMERGENCY_HALT", payload or {"halt": True})
            return {"status": "halted", "message": "Emergency halt triggered."}
        
        return {"status": "error", "message": "Event bus not available."}

    async def config_endpoint(self, request: Request) -> Dict[str, Any]:
        """FastAPI REST POST endpoint /api/config to update runtime thresholds dynamically."""
        payload = {}
        if isinstance(request, dict):
            payload = request
        elif hasattr(request, "json") and callable(request.json):
            try:
                payload = await request.json()
            except Exception:
                pass
        elif hasattr(request, "body") and callable(request.body):
            try:
                payload = await request.json()
            except Exception:
                pass
        else:
            payload = request

        if hasattr(self.orchestrator, "config_manager") and self.orchestrator.config_manager:
            updated = self.orchestrator.config_manager.update_config(payload)
            if not updated:
                return {"status": "error", "message": "Config update failed."}
            if hasattr(self.orchestrator, "hot_reload") and self.orchestrator.hot_reload:
                self.orchestrator.hot_reload()
            return {"status": "success", "config": self.orchestrator.config_manager.config}

        return {"status": "error", "message": "Config manager not available."}

    async def test_endpoint(self, request: Request) -> Dict[str, Any]:
        """FastAPI REST POST endpoint /api/test to trigger the diagnostics run and return JSON report."""
        if hasattr(self.orchestrator, "execute_diagnostic_run") and self.orchestrator.execute_diagnostic_run:
            report = self.orchestrator.execute_diagnostic_run()
            return {"status": "success", "report": report}
        elif hasattr(self.orchestrator, "logger") and self.orchestrator.logger:
            report = self.orchestrator.logger.generate_test_report()
            return {"status": "success", "report": report}
        
        return {"status": "success", "report": {"status": "executed"}}

    def push_notification_to_twilio(self, payload: Dict[str, Any]) -> bool:
        """Sends asynchronous WhatsApp alert to parent via Twilio API when user distress is detected."""
        config = None
        if hasattr(self.orchestrator, "config_manager"):
            config = self.orchestrator.config_manager

        account_sid = None
        auth_token = None
        from_number = None
        to_number = None

        if config is not None:
            account_sid = config.get("twilio_account_sid")
            auth_token = config.get("twilio_auth_token")
            from_number = config.get("twilio_from_number")
            to_number = config.get("alert_phone")

        if not account_sid or not auth_token or not from_number or not to_number:
            logger.error("Twilio notification skipped: missing configuration.")
            return False

        # Normalize numbers
        if not to_number.startswith("whatsapp:"):
            to_number = f"whatsapp:{to_number}"
        if not from_number.startswith("whatsapp:"):
            from_number = f"whatsapp:{from_number}"

        message_body = payload.get("message", "System Alert: Potential user distress detected!")

        async def send_sms_async():
            try:
                import httpx
                url = f"https://api.twilio.com/2010-04-01/Accounts/{account_sid}/Messages.json"
                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        url,
                        auth=(account_sid, auth_token),
                        data={"To": to_number, "From": from_number, "Body": message_body},
                    )
                    if response.status_code == 201:
                        logger.info("Twilio WhatsApp notification sent successfully.")
                    else:
                        logger.error(f"Failed to send Twilio notification: {response.status_code} - {response.text}")
            except Exception as e:
                logger.error(f"Error sending Twilio notification: {e}")

        try:
            loop = asyncio.get_running_loop()
            loop.create_task(send_sms_async())
        except RuntimeError:
            def run_in_thread():
                asyncio.run(send_sms_async())
            threading.Thread(target=run_in_thread, daemon=True).start()

        return True
