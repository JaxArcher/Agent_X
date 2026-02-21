""" 
Agent X Coder Voice Handler 
Text-to-Speech (OpenAI TTS) and Speech-to-Text (Whisper) with barge-in 
"""

import os
import queue
import threading
from typing import Callable, Optional
import wave
from io import BytesIO
import openai
import numpy as np

try:
    import sounddevice as sd
except ImportError:
    sd = None

class AXCVoiceHandler:
    """
    Handles voice input/output for Agent X Coder
    - TTS: OpenAI TTS (onyx voice)
    - STT: OpenAI Whisper
    - Barge-in: Can interrupt TTS during playback
    - Smart filtering: Doesn't speak code blocks
    """
    
    def __init__(self, config: dict, _pyaudio_module=None, _openai_client=None):
        self.config = config
        self.voice_config = config.get('voice', {})
        
        # OpenAI client
        if _openai_client:
             self.openai_client = _openai_client
        else:
            api_key = os.getenv("OPENAI_API_KEY")
            if api_key:
                self.openai_client = openai.OpenAI(api_key=api_key)
            else:
                self.openai_client = None
                print("Warning: OPENAI_API_KEY not found. Voice disabled.")
        
        # TTS settings
        self.tts_model = self.voice_config.get('tts_model', 'tts-1')
        self.tts_voice = self.voice_config.get('tts_voice', 'onyx')
        
        # STT settings
        self.stt_model = self.voice_config.get('stt_model', 'whisper-1')
        
        # State
        self.is_listening = False
        self.is_speaking = False
        self.interrupted = False
        self.auto_speak = self.voice_config.get('auto_speak_responses', True)
        
        self.sample_rate = 24000  # OpenAI TTS outputs at 24kHz
        
        # Callback for transcribed text
        self.on_speech_detected: Optional[Callable] = None
        
        if sd and self.openai_client:
            print("[OK] Voice Handler initialized (TTS: onyx, STT: whisper)")
        else:
            print("[WARNING] Voice Handler disabled (missing sounddevice or API key)")
    
    def should_speak(self, text: str) -> bool:
        """
        Determine if text should be spoken
        Smart filtering: don't speak code blocks
        
        Args:
            text: Text to check
            
        Returns:
            True if should speak, False if should skip
        """
        
        # Never speak code blocks
        if '```' in text:
            return False
        
        # Never speak if text is primarily code-like
        code_indicators = ['def ', 'class ', 'import ', 'from ', '{', '}', '    ', 'self.']
        code_count = sum(1 for indicator in code_indicators if indicator in text)
        if code_count > 3:
            return False
        
        # Never speak file paths
        if text.startswith('/') or text.startswith('data/') or text.startswith('C:'):
            return False
        
        # Never speak long technical outputs
        if len(text) > 500 and any(x in text for x in ['()', '{}', '[]', '    ']):
            return False
        
        # Everything else is OK to speak
        return True
    
    def speak(self, text: str, force: bool = False):
        """
        Convert text to speech with barge-in support
        
        Args:
            text: Text to speak
            force: Force speaking even if auto_speak is False
        """
        if not sd or not self.openai_client:
            return

        if not force and not self.auto_speak:
            return
        
        if not force and not self.should_speak(text):
            print("[Voice: Skipping code/technical output]")
            return
        
        self.is_speaking = True
        self.interrupted = False
        
        try:
            # Generate speech
            response = self.openai_client.audio.speech.create(
                model=self.tts_model,
                voice=self.tts_voice,
                input=text,
                response_format="pcm"  # Raw PCM for immediate playback
            )
            
            audio_data = response.content
            # Convert bytes to numpy array
            audio_np = np.frombuffer(audio_data, dtype=np.int16)
            
            # Use OutputStream for chunked playback to support interruption
            with sd.OutputStream(samplerate=self.sample_rate, channels=1, dtype='int16') as stream:
                chunk_size = 1024
                # We need to feed data in chunks
                idx = 0
                while idx < len(audio_np):
                    if self.interrupted:
                        print("[Voice: Interrupted]")
                        break
                    
                    end = min(idx + chunk_size, len(audio_np))
                    chunk = audio_np[idx:end]
                    # If chunk is smaller than chunk_size, pad or write? 
                    # write needs exact size? No, it blocks until consumed.
                    # Actually write expects consistent size if not checking?
                    # Let's just write what we have
                    stream.write(chunk)
                    idx = end
            
        except Exception as e:
            print(f"TTS Error: {e}")
        finally:
            self.is_speaking = False
    
    def start_listening(self):
        """Start continuous audio capture for STT"""
        if not sd:
            print("Audio capture unavailable")
            return
            
        if self.is_listening:
            print("Already listening")
            return
        
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        print("[MIC] Voice input started")
    
    def stop_listening(self):
        """Stop audio capture"""
        self.is_listening = False
        print("[MIC] Voice input stopped")
    
    def _listen_loop(self):
        """
        Continuous audio capture loop with:
        - Voice activity detection
        - Barge-in detection
        - Automatic transcription
        """
        try:
            # Open stream
            # We use a larger blocksize for VAD
            blocksize = 4096 
            stream = sd.InputStream(
                samplerate=16000,
                channels=1,
                dtype='int16',
                blocksize=blocksize
            )
            stream.start()
        except Exception as e:
            print(f"Microphone error: {e}")
            self.is_listening = False
            return
        
        frames = []
        silence_threshold = self.voice_config.get('silence_threshold', 500)
        silence_duration = 0
        recording = False
        
        print("[MIC] Listening for speech...")
        
        while self.is_listening:
            try:
                # Read audio block
                data, overflowed = stream.read(blocksize)
                if overflowed:
                    print("Warning: Audio buffer overflow")
                
                # Calculate volume (RMS)
                # data is numpy array of int16
                # Cast to float to avoid overflow during square
                data_float = data.astype(np.float32)
                rms = np.sqrt(np.mean(data_float**2))
                
                # Detect barge-in (speech while agent is speaking)
                if self.is_speaking and rms > silence_threshold:
                    self.interrupt_tts()
                
                # Voice activity detection
                if rms > silence_threshold:
                    if not recording:
                        print("[MIC] Recording...")
                    recording = True
                    silence_duration = 0
                    frames.append(data.tobytes())
                elif recording:
                    silence_duration += 1
                    frames.append(data.tobytes())
                    
                    # End of speech detected 
                    # blocksize is 4096, rate 16000 => ~0.25s per block
                    # 1.5s silence = ~6 blocks
                    silence_blocks = 6 
                    
                    if silence_duration > silence_blocks:
                        if len(frames) > 2:  # Minimum length
                            print("[MIC] Processing speech...")
                            self._process_audio(frames)
                        frames = []
                        recording = False
                        silence_duration = 0
                        
            except Exception as e:
                print(f"Audio capture error: {e}")
                break
        
        stream.stop()
        stream.close()
        print("[MIC] Listening stopped")
    
    def _process_audio(self, frames):
        """Transcribe captured audio using Whisper"""
        if not self.openai_client:
            return

        try:
            # Save frames to WAV file
            temp_file = "temp_audio.wav"
            wf = wave.open(temp_file, 'wb')
            wf.setnchannels(1)
            wf.setsampwidth(2) # 16-bit
            wf.setframerate(16000)
            wf.writeframes(b''.join(frames))
            wf.close()
            
            # Transcribe with Whisper
            with open(temp_file, "rb") as audio_file:
                transcript = self.openai_client.audio.transcriptions.create(
                    model=self.stt_model,
                    file=audio_file,
                    language="en"
                )
            
            transcribed_text = transcript.text.strip()
            
            if transcribed_text:
                print(f"[MIC] Transcribed: {transcribed_text}")
                
                # Callback to orchestrator
                if self.on_speech_detected:
                    self.on_speech_detected(transcribed_text)
            
            # Clean up
            os.remove(temp_file)
            
        except Exception as e:
            print(f"STT Error: {e}")
    
    def interrupt_tts(self):
        """Stop current speech (barge-in)"""
        self.interrupted = True
    
    def toggle_auto_speak(self):
        """Toggle automatic speaking of responses"""
        self.auto_speak = not self.auto_speak
        status = "ON" if self.auto_speak else "OFF"
        print(f"Auto-speak: {status}")
        return self.auto_speak
