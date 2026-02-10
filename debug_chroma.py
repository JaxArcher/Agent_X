import chromadb
try:
    client = chromadb.PersistentClient(path="data/axc_memory/chroma")
    print("Success")
except Exception as e:
    print(e)
