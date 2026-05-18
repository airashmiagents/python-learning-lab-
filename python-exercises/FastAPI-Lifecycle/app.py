from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello, RJ World!"}

@app.get("/health")
async def health():
    return {"message": "OK"}

@app.get("/calculator/add")
async def add(a: int, b: int):
    return {"result": a + b}

@app.get("/calculator/subtract")
async def subtract(a: int, b: int):
    return {"result": a - b}

@app.get("/calculator/multiply")
async def multiply(a: int, b: int):
    return {"result": a * b}