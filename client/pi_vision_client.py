import asyncio
import argparse
import sys
import logging
import time

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

try:
    import websockets
except ImportError:
    logger.error("Required package 'websockets' is not installed. Please install it using: pip install websockets")
    sys.exit(1)

# Check dependencies for camera
try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False
    logger.info("opencv-python not available. Will use simulated mock camera frames.")

async def send_frames(websocket, mock_mode, interval, emotion):
    """Periodically captures and sends vision frames (JPEG) to the server."""
    
    # Initialize camera if not in mock mode
    cap = None
    if not mock_mode and CV2_AVAILABLE:
        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                logger.warning("Could not open camera device. Falling back to mock frames.")
                cap = None
        except Exception as e:
            logger.error(f"Error initializing camera: {e}")
            cap = None

    try:
        while True:
            if cap is not None:
                ret, frame = cap.read()
                if ret:
                    # Compress frame to JPEG
                    success, encoded_image = cv2.imencode(".jpg", frame)
                    if success:
                        frame_bytes = encoded_image.tobytes()
                        logger.info(f"Sending real frame ({len(frame_bytes)} bytes)...")
                        await websocket.send(frame_bytes)
                    else:
                        logger.error("Failed to compress frame to JPEG.")
                else:
                    logger.error("Failed to capture frame from camera.")
            else:
                # Simulated mock mode
                if emotion == "sad":
                    frame_bytes = b"sad_image"
                else:
                    frame_bytes = b"neutral_image"
                
                logger.info(f"[Mock Vision] Sending simulated {emotion} image frame ({len(frame_bytes)} bytes)...")
                await websocket.send(frame_bytes)

            await asyncio.sleep(interval)
    finally:
        if cap is not None:
            cap.release()

async def main():
    parser = argparse.ArgumentParser(description="Pi Vision Client")
    parser.add_argument("--server", default="ws://localhost:8000/vision", help="Server WebSocket URL")
    parser.add_argument("--mock", action="store_true", help="Force simulated/mock vision frames")
    parser.add_argument("--interval", type=float, default=2.0, help="Interval in seconds between sending frames")
    parser.add_argument("--emotion", default="neutral", choices=["neutral", "sad"], help="Mock emotion to simulate (neutral or sad)")
    args = parser.parse_args()

    logger.info(f"Connecting to Vision Gateway at {args.server}...")
    try:
        async with websockets.connect(args.server) as websocket:
            logger.info("Connected successfully.")
            await send_frames(websocket, args.mock, args.interval, args.emotion)
    except Exception as e:
        logger.error(f"Connection or runtime error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Client stopped by user.")
