from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import os
import chromadb
import json

CHROMA_HOST = os.getenv("CHROMA_HOST", "chromadb")  # set to chroma container hostname/IP
CHROMA_PORT = int(os.getenv("CHROMA_PORT", "8070"))
CHROMA_URL = f"http://{CHROMA_HOST}:{CHROMA_PORT}"

collection_name = "ZE_TEST"
chroma_client = chromadb.HttpClient(host="localhost", port=8070)
collection = chroma_client.get_or_create_collection(collection_name)

app = FastAPI()

class QueryRequest(BaseModel):
    collection: str = "default"
    embedding: str
    n_results: int = 5
    include: list[str] = ["documents", "metadatas", "distances"]

@app.post("/retrieve")
def retrieve(q: QueryRequest):
    #if not q.embedding:
    #    raise HTTPException(status_code=400, detail="embedding required")
    #url = f"{CHROMA_URL}/collections/{q.collection}/query"
    #payload = {
    #    "n_results": q.n_results,
    #    "query_embeddings": [q.embedding],
    #    "include": q.include
    #}
    #print(payload)
    #resp = requests.post(url, json=payload, timeout=30)
    #if resp.status_code != 200:
    #    raise HTTPException(status_code=502, detail=f"chroma error: {resp.text}")
    #return resp.json()
    res = collection.query(
        query_texts=[q.embedding],
        n_results=10,
    )
    return {"text" : res }




