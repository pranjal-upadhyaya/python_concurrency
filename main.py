from app.io_bound_concurrency.synchronous_sample import run as sync_run
from app.io_bound_concurrency.multithread_sample import run as multithread_run
from app.io_bound_concurrency.async_sample import run as async_run
import asyncio


callables = [sync_run, multithread_run, async_run]

if __name__ == "__main__":
    for callable_func in callables:
        run_counter = 5
        while run_counter > 0:
            if callable_func != async_run:
                callable_func()
            else:
                asyncio.run(callable_func())
            run_counter -= 1