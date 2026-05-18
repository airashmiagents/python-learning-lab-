from fastapi import FastAPI
import asyncio
import time

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"message": "OK"}

@app.get("/root")
async def read_root():
    return {"message": "Hello, World!"}

@app.get("/async")
async def read_async():
    await asyncio.sleep(1)
    return {"message": "Hello, Async!"}