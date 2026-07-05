import asyncio
import argparse
import sys
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

try:
    import websockets
except ImportError:
    logger.error("Required package 'websockets' is not installed. Please install it using: pip install websockets")
    sys.exit(1)

# Check sounddevice availability
try:
    import sounddevice as sd
    import numpy as np
    SD_AVAILABLE = True
except ImportError:
    SD_AVAILABLE = False
    logger.info("sounddevice or numpy not available. Will use simulated mock audio loop.")

async def send_audio(websocket, mock_mode, text_to_send=None):
    """Sends audio chunks (real or simulated) to the server."""
    sample_rate = 16000
    channels = 1
    # 0.1 second chunk size
    chunk_size = int(sample_rate * 0.1) 
    
    if text_to_send:
        logger.info(f"Sending custom text payload for STT testing: '{text_to_send}'")
        await websocket.send(text_to_send.encode("utf-8"))
        await asyncio.sleep(0.5)
        # Send a silent chunk to trigger VAD transition (speech -> silence -> process)
        silent_chunk = b"\x00" * (chunk_size * 2)
        await websocket.send(silent_chunk)
        return

    if not mock_mode and SD_AVAILABLE:
        logger.info("Starting real audio recording stream (16kHz, 16-bit mono PCM)...")
        # Queue for thread-safe audio chunk transfer
        queue = asyncio.Queue()
        loop = asyncio.get_running_loop()

        def callback(indata, frames, time_info, status):
            if status:
                logger.warning(f"Audio status: {status}")
            # Convert float32 array to int16 PCM bytes
            pcm_data = (indata * 32767).astype(np.int16).tobytes()
            loop.call_soon_threadsafe(queue.put_nowait, pcm_data)

        stream = sd.InputStream(samplerate=sample_rate, channels=channels, dtype='float32', callback=callback, blocksize=chunk_size)
        with stream:
            while True:
                chunk = await queue.get()
                await websocket.send(chunk)
    else:
        logger.info("Starting simulated mock audio loop. Sending silence/mock frames...")
        # Send some mock words first to demonstrate function
        words = ["hello", "time", "how are you", "STOP"]
        word_index = 0
        while True:
            # Periodically send a phrase as bytes for STT translation, followed by silence
            phrase = words[word_index % len(words)]
            word_index += 1
            logger.info(f"[Mock Audio] Simulating speech input: '{phrase}'")
            await websocket.send(phrase.encode("utf-8"))
            
            # Send silence to complete the speech block
            await asyncio.sleep(0.2)
            logger.info("[Mock Audio] Simulating silence...")
            silent_chunk = b"\x00" * (chunk_size * 2)
            await websocket.send(silent_chunk)
            
            # Sleep before next utterance
            await asyncio.sleep(5.0)

async def receive_responses(websocket):
    """Receives responses from the server and prints/plays them."""
    try:
        async for message in websocket:
            if isinstance(message, str):
                logger.info(f"Received JSON response from server: {message}")
            elif isinstance(message, bytes):
                logger.info(f"Received audio response bytes: {len(message)} bytes")
                # Try to play back audio using sounddevice if available
                if SD_AVAILABLE:
                    try:
                        # Decode mock/UTF-8 or PCM bytes
                        try:
                            decoded_text = message.decode("utf-8")
                            logger.info(f"Playback Simulated Speech Text: '{decoded_text}'")
                        except UnicodeDecodeError:
                            # Play raw pcm bytes
                            audio_data = np.frombuffer(message, dtype=np.int16).astype(np.float32) / 32768.0
                            sd.play(audio_data, 16000)
                            sd.wait()
                    except Exception as e:
                        logger.error(f"Playback failed: {e}")
                else:
                    try:
                        decoded_text = message.decode("utf-8")
                        logger.info(f"[Simulated Playback] Spoken output: '{decoded_text}'")
                    except UnicodeDecodeError:
                        logger.info("[Simulated Playback] Playing raw audio bytes.")
    except websockets.exceptions.ConnectionClosed:
        logger.info("Server closed the connection.")

async def main():
    parser = argparse.ArgumentParser(description="Pi Audio Client")
    parser.add_argument("--server", default="ws://localhost:8000/audio", help="Server WebSocket URL")
    parser.add_argument("--mock", action="store_true", help="Force simulated/mock audio recording")
    parser.add_argument("--send-msg", default=None, help="Send a single text message and exit")
    args = parser.parse_args()

    logger.info(f"Connecting to Gateway Server at {args.server}...")
    try:
        async with websockets.connect(args.server) as websocket:
            logger.info("Connected successfully.")
            
            if args.send_msg:
                # Direct message mode
                await send_audio(websocket, mock_mode=True, text_to_send=args.send_msg)
                # Read any response back
                try:
                    await asyncio.wait_for(receive_responses(websocket), timeout=3.0)
                except asyncio.TimeoutError:
                    pass
            else:
                # Concurrent send/receive
                await asyncio.gather(
                    send_audio(websocket, args.mock),
                    receive_responses(websocket)
                )
    except Exception as e:
        logger.error(f"Connection or runtime error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Client stopped by user.")
