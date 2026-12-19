# Coroutine is simply a function that can pause its execution and resume later, allowing python to do other things in the meantime 
'''
Think of it like this: Imagine you're cokking food: 
1. You put water on the stove 2. While waiting for the water to boil, you chop vegrtables. 3. Once the water boils, you sontinue cooking. 
'''
import asyncio , time

async def greet():   # Creates an asynchronous function 
    print("start")   # Creates a coroutine object ( it doesn't execute yet)
    time.sleep(5)  # pauses this coroutine while waiting
    print("done") 

asyncio.run(greet()) # Runs the coroutine
