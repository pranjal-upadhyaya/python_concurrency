from app.io_bound_concurrency.synchronous_sample import run as sync_run
from app.io_bound_concurrency.multithread_sample import run as multithread_run
from app.io_bound_concurrency.async_sample import run as async_run
import asyncio

run_counter = 5
if __name__ == "__main__":
    while run_counter > 0:
        asyncio.run(async_run())
        run_counter -= 1