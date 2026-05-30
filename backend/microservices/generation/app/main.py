import asyncio

from app.core.kafka import close_producer
from app.services.consumer import run_worker


async def main():
    try:
        await run_worker()
    finally:
        await close_producer()


if __name__ == "__main__":
    asyncio.run(main())
