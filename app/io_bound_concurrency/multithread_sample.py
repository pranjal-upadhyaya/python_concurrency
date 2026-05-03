import threading
from concurrent.futures import ThreadPoolExecutor
import time
from typing import List
import requests

thread_local = threading.local()

def run():
    sites = [
        "https://www.jython.org",
        "http://olympus.realpython.org/dice",
    ]*80
    start_time = time.time()
    download_all_sites(sites)
    duration = time.time() - start_time
    message = f"Multithreaded io run: Downloaded {len(sites)} sites in {duration} seconds"
    print(message)
    with open("logger.txt", "a") as file:
        print(message, file=file)

def download_all_sites(sites: List[str]):
    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(download_site, sites)
    return

def download_site(url: str):
    session = get_thread_session()
    with session.get(url) as response:
        status_code = response.status_code
        content = response.content
        print(f"Read {len(content)} bytes from url {url}")

        return None

def get_thread_session():
    if not hasattr(thread_local, "session"):
        thread_local.session = requests.Session()
    return thread_local.session

if __name__ == "__main__":
    run()