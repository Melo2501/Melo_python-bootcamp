from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from time import perf_counter

from work import process


def measure(run, tasks, workers):
    start = perf_counter()
    results = run(tasks, workers)
    end = perf_counter()

    passed = end-start
    return results, passed


def run_sequential(tasks, workers):
    # TODO: Call process(task) for each task, one after another
    results =[]
    for task in tasks:
    # TODO: Return the results as a list. workers is not needed here
        result = process(task)
        results.append(result)
    return results

def run_threaded(tasks, workers):
    result = []
    # TODO: Map process over the tasks with a ThreadPoolExecutor of max_workers=workers
    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(process, tasks))
    # TODO: Return the results as a list
    return result


def run_processes(tasks, workers):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(process, tasks))
    return results
    # TODO: Do the same with a ProcessPoolExecutor

