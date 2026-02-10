import os
import chromadb
try:
    from chromadb.config import Settings
except ImportError:
    Settings = None

print("Checking environment variables...")
for key, val in os.environ.items():
    if "CHROMA" in key:
        print(f"{key}={val}")

print("\nTesting ChromaDB PersistentClient...")
try:
    client = chromadb.PersistentClient(path="data/axc_memory/chroma")
    print("Success")
except Exception as e:
    print(f"Failed: {e}")
