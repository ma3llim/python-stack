import asyncio
import time


async def brew_chai(name):
    print(f"Brewing {name} chai....")
    await asyncio.sleep(3)
    print(f"{name} Chai is ready")


async def main():
    await asyncio.gather(
        brew_chai("Masala Chai"), brew_chai("Green Chai"), brew_chai("Ginger Chai")
    )


asyncio.run(main())
