import asyncio, time

async def worker(name, delay):
    print(f"{name} start")
    # await asyncio.sleep(delay)
    time.sleep(delay)
    print(f"{name} done")


async def main():
    t = time.perf_counter()
    await asyncio.gather(worker("A",3), worker("B", 5))  # Run multiple coroutines concurrenlty 
    # await worker("A",3)
    # await worker("B",5)
    # worker("A",time.sleep(2)) 
    # worker("B",time.sleep(2)) 

    print(f"total: {time.perf_counter() - t:.1f}s")

asyncio.run(main())




# This is a very important example because it demonstrates the difference between asynchronous waiting (asyncio.sleep) and blocking waiting (time.sleep).

# Although you're using asyncio.gather(), your code is actually running almost sequentially, not concurrently.

# Let's understand why.

# 1. Your worker function

# python
# async def worker(name, delay):
#     print(f"{name} start")
#     # await asyncio.sleep(delay)
#     time.sleep(delay)
#     print(f"{name} done")
# Look at these two lines:


# python
# # await asyncio.sleep(delay)
# time.sleep(delay)
# They do very different things.

# asyncio.sleep()

# time.sleep()

# Non-blocking

# Blocking

# Allows other coroutines to run

# Blocks the event loop

# Works with await

# Does not use await

# The important thing: time.sleep() blocks the entire thread, including the asyncio event loop.

# 2. What happens when you run your code?

# python
# await asyncio.gather(
#     worker("A", 3),
#     worker("B", 5)
# )
# You might expect:

# A starts and waits 3 seconds.

# B starts and waits 5 seconds.

# Total time = 5 seconds.

# But that's NOT what happens!

# Here's the actual execution:

# Actual execution timeline

# Worker A starts

# Prints A start.

# Worker A calls time.sleep(3)

# The entire event loop gets blocked for 3 seconds. Worker B cannot start.

# Worker A finishes

# Prints A done.

# Worker B starts

# Prints B start.

# Worker B calls time.sleep(5)

# The event loop gets blocked for another 5 seconds.

# Worker B finishes

# Prints B done.

# Total execution time

# 8 seconds
# 3. What will be the output?

# text
# A start
# A done
# B start
# B done
# total: 8.0s
# Notice that even though you used asyncio.gather(), the execution was sequential.

# Why?

# Because time.sleep() doesn't allow the event loop to switch to another coroutine.

# 4. Now let's replace time.sleep() with asyncio.sleep()
# Change your worker function:


# python
# async def worker(name, delay):
#     print(f"{name} start")
#     await asyncio.sleep(delay)
#     print(f"{name} done")
# Now run:


# python
# import asyncio, time

# async def worker(name, delay):
#     print(f"{name} start")
#     await asyncio.sleep(delay)
#     print(f"{name} done")


# async def main():
#     t = time.perf_counter()

#     await asyncio.gather(
#         worker("A", 3),
#         worker("B", 5)
#     )

#     print(f"total: {time.perf_counter() - t:.1f}s")

# asyncio.run(main())
# Output:


# text
# A start
# B start
# A done
# B done
# total: 5.0s
# Why 5 seconds?

# A waits for 3 seconds.

# B waits for 5 seconds.

# Both waits happen concurrently.

# asyncio.gather() waits until both finish.

# So the total time is approximately 5 seconds, not 8.

# 5. Visual comparison
# Using time.sleep()

# Blocking
# Worker A

# 3 seconds

# Worker B

# 5 seconds

# Total = 8 seconds

# Using await asyncio.sleep()

# Non-blocking
# Worker A

# 3 seconds

# Worker B

# 5 seconds

# Total = 5 seconds

# 6. Then why do we need time.sleep()?
# time.sleep() is perfectly fine in normal synchronous Python code.

# For example:


# python
# import time

# def worker():
#     print("Start")
#     time.sleep(3)
#     print("Done")

# worker()
# But when you're working with asyncio, you generally want to use:


# python
# await asyncio.sleep(3)
# because it allows other coroutines to run while waiting.

# Remember this golden rule for FastAPI:

# Inside an async def function, avoid blocking operations like time.sleep() when possible.

# Use await asyncio.sleep() for asynchronous delays.

# Use asynchronous database/API libraries when working with async endpoints.

# The biggest takeaway:

# asyncio.gather() alone doesn't guarantee concurrency. Your coroutines must also cooperate with the event loop by yielding control, typically through await.


