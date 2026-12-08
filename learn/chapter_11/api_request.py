import asyncio
from asyncio import Semaphore

import aiohttp
from aiohttp import ClientSession

from util.async_timer import async_timed


async def get_url(
    url: str,
    session: ClientSession,
    semaphore: Semaphore,
):
    print('Waiting for semaphore...')

    async with semaphore:
        print('Acquired semaphore, requesting...')
        response = await session.get(url)
        print('Finished requesting')
        return response.status

@async_timed()
async def main():
    semaphore = Semaphore(10)
    url = 'https://www.example.com'

    async with aiohttp.ClientSession() as session:
        tasks = [get_url(url, session, semaphore)
                 for _ in range(1000)]
        await asyncio.gather(*tasks)

asyncio.run(main())