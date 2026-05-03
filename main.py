from app.io_bound_concurrency.synchronous_sample import run


run_counter = 5
if __name__ == "__main__":
    while run_counter > 0:
        run()
        run_counter -= 1