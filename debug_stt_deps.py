
import sys
import os

print(f"Python Version: {sys.version}")

try:
    import pyaudio
    print("PyAudio: OK")
except ImportError as e:
    print(f"PyAudio: FAIL ({e})")

try:
    import audioop
    print("audioop: OK")
except ImportError:
    print("audioop: FAIL (Standard lib)")
    try:
        import audioop_lts
        print("audioop_lts: OK")
    except ImportError:
        print("audioop_lts: FAIL")

try:
    import openai
    print("openai: OK")
except ImportError:
    print("openai: FAIL")

print(f"OPENAI_API_KEY set: {'OPENAI_API_KEY' in os.environ}")
