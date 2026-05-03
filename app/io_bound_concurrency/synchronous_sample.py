import time
from typing import List
import requests


def run():
    sites = [
        "https://www.jython.org",
        "http://olympus.realpython.org/dice",
    ]*80
    start_time = time.time()
    download_all_sites(sites)
    duration = time.time() - start_time
    message = f"Synchronous io run: Downloaded {len(sites)} sites in {duration} seconds"
    print(message)
    with open("logger.txt", "a") as file:
        print(message, file=file)

def download_all_sites(sites: List[str]):
    with requests.Session() as session:
        for url in sites:
            download_site(url, session)
    return

def download_site(url: str, session: requests.Session):
    with session.get(url) as response:
        status_code = response.status_code
        content = response.content
        print(f"Read {len(content)} bytes from url {url}")

        return None

if __name__ == "__main__":
    run()