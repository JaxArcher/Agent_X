"""
Test voice handler
"""

import unittest
from unittest.mock import MagicMock
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.axc_voice import AXCVoiceHandler

class TestVoiceHandler(unittest.TestCase):
    
    def setUp(self):
        self.config = {
            'voice': {
                'enabled': True,
                'tts_model': 'tts-1',
                'tts_voice': 'onyx',
                'stt_model': 'whisper-1',
                'auto_speak_responses': True,
                'silence_threshold': 500
            }
        }
        
    def test_should_speak_filtering(self):
        """Test smart filtering of code blocks"""
        # We assume dependencies are handled gracefully or mocked inside if needed
        # Since we just test should_speak, we can init with defaults
        # But to avoid warnings/prints about keys, we can inject minimal mocks
        print("\nRunning test_should_speak_filtering...")
        handler = AXCVoiceHandler(self.config, _pyaudio_module=MagicMock(), _openai_client=MagicMock())
        
        val = handler.should_speak("Hello")
        self.assertTrue(val)
        
        val = handler.should_speak("```python code```")
        self.assertFalse(val)
        
        val = handler.should_speak("def init(self): return self.value")
        self.assertFalse(val)
        
        val = handler.should_speak("d:/agent_x/src/main.py")
        self.assertFalse(val)

    def test_speak_execution(self):
        """Test speak method execution"""
        print("\nRunning test_speak_execution...")
        os.environ['OPENAI_API_KEY'] = 'sk-test'
        
        # Mock PyAudio module
        mock_pyaudio_mod = MagicMock()
        mock_pa_instance = MagicMock()
        mock_pyaudio_mod.PyAudio.return_value = mock_pa_instance
        
        # Mock stream
        mock_stream = MagicMock()
        mock_pa_instance.open.return_value = mock_stream
        
        # Mock OpenAI client
        mock_openai_client = MagicMock()
        mock_response = MagicMock()
        mock_response.content = b'audio_data_123'
        mock_openai_client.audio.speech.create.return_value = mock_response
        
        # Inject!
        handler = AXCVoiceHandler(self.config, _pyaudio_module=mock_pyaudio_mod, _openai_client=mock_openai_client)
        
        # Test speak
        handler.speak("Hello world", force=True)
        
        # Verify calls
        mock_openai_client.audio.speech.create.assert_called()
        mock_pa_instance.open.assert_called()
        mock_stream.write.assert_called()
        
    def test_missing_dependencies_handling(self):
        """Test graceful degradation if dependencies missing"""
        print("\nRunning test_missing_dependencies_handling...")
        # Init without injection - should handle missing libs gracefully (warn only)
        # We mock print to suppress output? Or just let it print.
        handler = AXCVoiceHandler(self.config)
        # On this env, dependencies are missing (or mocked globally if polluted, but here cleaner)
        # Actually in this env pyaudio IS missing (except my pip install failed/succeeded? Step 563 failed?)
        # Step 566 output: "No module named 'pyaudio'". So it IS missing.
        self.assertIsNone(handler.audio)

if __name__ == '__main__':
    unittest.main()
