import time, asyncio
from fastapi import FastAPI

app = FastAPI()

@app.get("/async-blocking")
async def async_blocking():
    time.sleep(3)
    return {"route": "async def + time.sleep"}

@app.get("/sync-blocking")
def sync_blocking():
    time.sleep(3)
    return {"route": "def + time.sleep"}

@app.get("/async-nonblocking")
async def async_nonblocking():
    await asyncio.sleep(3)
    return {"route": "async def + asyncio.sleep"}