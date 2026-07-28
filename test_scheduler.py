from modules.process import Process
from modules.fcfs import fcfs
from modules.sjf import sjf
from modules.round_robin import round_robin
from modules.priority_scheduling import priority_scheduling


def test_fcfs():
    processes = [
        Process("P1", 0, 5),
        Process("P2", 1, 3)
    ]

    results, _ = fcfs(processes)

    print("\nFCFS Test Output:")
    for r in results:
        print(r)


def test_sjf():
    processes = [
        Process("P1", 0, 6),
        Process("P2", 1, 2),
        Process("P3", 2, 8)
    ]

    results, _ = sjf(processes)

    print("\nSJF Test Output:")
    for r in results:
        print(r)


def test_round_robin():
    processes = [
        Process("P1", 0, 5),
        Process("P2", 1, 4)
    ]

    results, _ = round_robin(processes, 2)

    print("\nRound Robin Test Output:")
    for r in results:
        print(r)


def test_priority():
    processes = [
        Process("P1", 0, 5, 2),
        Process("P2", 1, 3, 1)
    ]

    results, _ = priority_scheduling(processes)

    print("\nPriority Test Output:")
    for r in results:
        print(r)


if __name__ == "__main__":
    test_fcfs()
    test_sjf()
    test_round_robin()
    test_priority()