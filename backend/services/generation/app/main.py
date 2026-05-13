import asyncio

from app.services.consumer import run_worker

if __name__ == "__main__":
    asyncio.run(run_worker())
