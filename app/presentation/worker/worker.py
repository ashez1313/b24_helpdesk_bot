import asyncio


class Worker:
    async def run(self):
        while True:
            print("Processing queue...")
            await asyncio.sleep(5)