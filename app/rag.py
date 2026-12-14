import chromadb
from pathlib import Path
import hashlib

def collection():
    return chromadb.PersistentClient(path='./chroma_data').get_or_create_collection('research')

def ingest(path):
    p = Path(path)
    text = p.read_text(encoding='utf-8')
    chunks = [text[i:i+1000] for i in range(0,len(text),800)]
    if chunks:
        collection().upsert(ids=[hashlib.sha256(f'{p}:{i}:{x}'.encode()).hexdigest() for i,x in enumerate(chunks)],documents=chunks,metadatas=[{'source':str(p)} for _ in chunks])
    return len(chunks)

def retrieve(question):
    c=collection()
    if not c.count(): return []
    r=c.query(query_texts=[question],n_results=min(4,c.count()))
    return [{'text':d,'source':m['source']} for d,m in zip(r['documents'][0],r['metadatas'][0])]

if __name__=='__main__':
    import sys
    print(ingest(sys.argv[1]))
