import asyncio
import time
from typing import List
import aiohttp


async def run():
    sites = [
        "https://www.jython.org",
        "http://olympus.realpython.org/dice",
    ]*80
    start_time = time.time()
    await download_all_sites(sites)
    duration = time.time() - start_time
    message = f"Synchronous io run: Downloaded {len(sites)} sites in {duration} seconds"
    print(message)
    with open("logger.txt", "a") as file:
        print(message, file=file)

async def download_all_sites(sites: List[str]):
    async with aiohttp.ClientSession() as session:
        tasks = [download_site(url, session) for url in sites]
        await asyncio.gather(*tasks, return_exceptions=True)

async def download_site(url: str, session: aiohttp.ClientSession):
    async with session.get(url) as response:
        status_code = response.status_code
        content = response.content
        print(f"Read {len(content)} bytes from url {url}")

        return None

if __name__ == "__main__":
    run()