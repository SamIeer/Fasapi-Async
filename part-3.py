import asyncio, time

async def heartbeat():
    for _ in range(10):
        print("tick")
        await asyncio.sleep(0.5)

async def worker(name, delay, use_async):
    print(f"{name} start")
    if use_async:
        await asyncio.sleep(delay)
    else:
        time.sleep(delay)
    print(f"{name} done")

async def main():
    await asyncio.gather(heartbeat(), worker("A", 3, use_async=False))


asyncio.run(main())