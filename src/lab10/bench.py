import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n):
    values = list(range(n))
    queue = deque(values)
    list_time = timeit.timeit(lambda: values.pop(0), number=n)
    deque_time = timeit.timeit(lambda: queue.popleft(), number=n)
    return list_time, deque_time


def bench_prepend(n):
    values = []
    head = None

    def list_insert():
        values.insert(0, 0)

    def linked_insert():
        nonlocal head
        head = ll_prepend(head, 0)

    return (timeit.timeit(list_insert, number=n),
            timeit.timeit(linked_insert, number=n))


def main():
    rows = []
    print(f"{'operation':<18} {'n':>8} {'list, s':>12} {'deque/ll, s':>12} {'ratio':>10}")
    for operation, benchmark in (("queue", bench_queue), ("prepend", bench_prepend)):
        for n in (10_000, 100_000):
            list_time, other_time = benchmark(n)
            row = (operation, n, f"{list_time:.8f}", f"{other_time:.8f}",
                   f"{list_time / other_time:.2f}")
            rows.append(row)
            print(f"{row[0]:<18} {row[1]:>8} {row[2]:>12} {row[3]:>12} {row[4]:>10}")
    write_csv(rows, "data/lab10/bench.csv", ("operation", "n", "list_s", "deque_or_ll_s", "ratio"))


if __name__ == "__main__":
    main()
