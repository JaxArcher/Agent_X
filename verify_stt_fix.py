
import os
import sys
import time
from dotenv import load_dotenv

# Mock config
config = {
    'voice': {
        'enabled': True,
        'tts_model': 'tts-1',
        'stt_model': 'whisper-1',
        'auto_speak_responses': False
    }
}

try:
    from src.axc_voice import AXCVoiceHandler
    print("Import successful")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

# Initialize
try:
    # load env for api key
    load_dotenv()
    
    # Check if we have API key, otherwise mock client
    if not os.getenv("OPENAI_API_KEY"):
         print("No API Key, mocking OpenAI client")
         class MockClient:
             pass
         client = MockClient()
    else:
         client = None

    voice = AXCVoiceHandler(config, _openai_client=client)
    print("Initialization successful")
    
    # Check dependencies
    import sounddevice as sd
    import numpy as np
    print(f"SoundDevice version: {sd.__version__}")
    print(f"Numpy version: {np.__version__}")

    # Check methods exist
    if hasattr(voice, 'speak') and hasattr(voice, 'start_listening'):
        print("Methods verified")
        
    # Try starting listening (shortly)
    try:
        voice.start_listening()
        print("Listening started")
        time.sleep(1)
        voice.stop_listening()
        print("Listening stopped")
    except Exception as e:
        print(f"Listening failed: {e}")

except Exception as e:
    print(f"Test failed: {e}")
    import traceback
    traceback.print_exc()
