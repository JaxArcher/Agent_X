"""
Test script for Voice Handler logic
Verifies Smart Filtering, TTS calls, and STT processing without hardware
"""
import os
import sys
from unittest.mock import MagicMock, patch

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from src.axc_voice import AXCVoiceHandler

def test_voice_logic():
    print("Testing Voice Handler Logic...\n")
    
    # Mock config
    config = {
        'voice': {
            'enabled': True,
            'tts_model': 'tts-1',
            'tts_voice': 'onyx',
            'stt_model': 'whisper-1',
            'auto_speak_responses': True
        }
    }
    
    # Mock OpenAI client
    mock_client = MagicMock()
    mock_client.audio.speech.create.return_value = MagicMock(content=b'audio_data')
    mock_client.audio.transcriptions.create.return_value = MagicMock(text="Hello world")
    
    # Mock PyAudio
    mock_pyaudio = MagicMock()
    mock_pyaudio.paInt16 = 2
    
    # Initialize handler
    handler = AXCVoiceHandler(config, _pyaudio_module=mock_pyaudio, _openai_client=mock_client)
    
    print("[OK] Voice Handler initialized with mocks")
    
    # 1. Test Smart Filtering
    print("\n1. Testing Smart Filtering")
    
    test_cases = [
        ("Hello, how are you?", True),
        ("```python\nprint('hello')\n```", False),
        ("Here is the code:\ndef foo():\n    return True", False), # Contains code indicators
        ("The file path is /home/user/data", False),
        ("Check this out", True)
    ]
    
    for text, expected in test_cases:
        result = handler.should_speak(text)
        status = "[OK]" if result == expected else "[FAIL]"
        print(f"{status} Text: '{text[:20]}...' -> Should speak: {result} (Expected: {expected})")
        
    # 2. Test TTS
    print("\n2. Testing TTS")
    handler.speak("Hello world")
    
    if mock_client.audio.speech.create.called:
        print("[OK] TTS API called")
        args = mock_client.audio.speech.create.call_args[1]
        print(f"  - Model: {args['model']}")
        print(f"  - Voice: {args['voice']}")
        print(f"  - Input: {args['input']}")
    else:
        print("[FAIL] TTS API not called")
        
    # 3. Test STT processing
    print("\n3. Testing STT Processing")
    
    # Set callback
    callback_mock = MagicMock()
    handler.on_speech_detected = callback_mock
    
    # Simulate processing audio frames
    handler._process_audio([b'frame1', b'frame2'])
    
    if mock_client.audio.transcriptions.create.called:
        print("[OK] STT API called")
        if callback_mock.called:
            print(f"[OK] Callback triggered with: '{callback_mock.call_args[0][0]}'")
        else:
            print("[FAIL] Callback not triggered")
    else:
        print("[FAIL] STT API not called")
        
    print("\nAll tests completed.")

if __name__ == "__main__":
    test_voice_logic()
