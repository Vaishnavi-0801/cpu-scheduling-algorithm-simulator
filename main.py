"""
╔══════════════════════════════════════════════════════════════╗
║         CPU Scheduling Algorithm Simulator                   ║
║         with Performance Analysis                            ║
║                                                              ║
║  Algorithms : FCFS | SJF | Round Robin | Priority            ║
║  Metrics    : Waiting Time | Turnaround Time | Gantt Chart   ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys

# ── Make sure project root is on the path ────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))

from modules.fcfs                import fcfs
from modules.sjf                 import sjf
from modules.round_robin         import round_robin
from modules.priority_scheduling import priority_scheduling

from utils.input_handler  import (get_processes, get_time_quantum,
                                   get_algorithm_choice, load_sample_processes)
from utils.visualization  import (print_gantt_chart, print_results_table,
                                   print_comparison_table)
from utils.metrics        import compute_averages, build_comparison

# ── ANSI helpers ─────────────────────────────────────────────────────────────
RESET   = "\033[0m"
BOLD    = "\033[1m"
GREEN   = "\033[92m"
CYAN    = "\033[96m"
YELLOW  = "\033[93m"
MAGENTA = "\033[95m"
RED     = "\033[91m"


def clear():
    os.system("clear" if os.name == "posix" else "cls")


def banner():
    print(f"""
{BOLD}{CYAN}
  ╔══════════════════════════════════════════════════════════════╗
  ║        CPU SCHEDULING ALGORITHM SIMULATOR                    ║
  ║        with Performance Analysis                             ║
  ╠══════════════════════════════════════════════════════════════╣
  ║  Algorithms : FCFS | SJF | Round Robin | Priority            ║
  ║  Metrics    : Waiting Time | Turnaround Time | Gantt Chart   ║
  ╚══════════════════════════════════════════════════════════════╝
{RESET}""")


def ask_use_sample():
    """Ask the user if they want to use sample data or enter their own."""
    print(f"  {YELLOW}Do you want to use sample processes (quick demo) or enter your own?{RESET}")
    print(f"  {GREEN}1.{RESET} Use sample processes")
    print(f"  {GREEN}2.{RESET} Enter my own processes")
    while True:
        choice = input(f"\n  {YELLOW}Your choice [1/2]: {RESET}").strip()
        if choice in ("1", "2"):
            return choice == "1"
        print(f"  {RED}Please enter 1 or 2.{RESET}")


def show_sample_info(processes):
    print(f"\n  {BOLD}{CYAN}── Sample Process Data ────────────────────────{RESET}")
    print(f"  {'PID':<6} {'Arrival':>8} {'Burst':>7} {'Priority':>9}")
    print("  " + "─" * 34)
    for p in processes:
        print(f"  {GREEN}{p.pid:<6}{RESET} {p.arrival_time:>8} {p.burst_time:>7} {p.priority:>9}")
    print()


def run_single(algo_name, processes, time_quantum=None):
    """Run a single algorithm and display results."""
    print(f"\n{BOLD}{MAGENTA}  {'═'*54}{RESET}")
    print(f"{BOLD}{MAGENTA}  {algo_name.upper():^54}{RESET}")
    print(f"{BOLD}{MAGENTA}  {'═'*54}{RESET}")

    if algo_name == "FCFS":
        results, gantt = fcfs(processes)
    elif algo_name == "SJF":
        results, gantt = sjf(processes)
    elif algo_name == "Round Robin":
        results, gantt = round_robin(processes, time_quantum)
    elif algo_name == "Priority Scheduling":
        results, gantt = priority_scheduling(processes)
    else:
        return

    print_gantt_chart(gantt, title=f"{algo_name} — Gantt Chart")
    print_results_table(results, title=f"{algo_name} — Process Results")

    avg = compute_averages(results)
    print(f"  {BOLD}Summary → "
          f"Avg Waiting Time: {YELLOW}{avg['avg_wt']}{RESET}  "
          f"Avg Turnaround Time: {CYAN}{avg['avg_tat']}{RESET}\n")


def run_all(processes, time_quantum):
    """Run all algorithms and display a comparison table."""
    algorithms = {
        "FCFS"               : lambda: fcfs(processes),
        "SJF"                : lambda: sjf(processes),
        "Round Robin"        : lambda: round_robin(processes, time_quantum),
        "Priority Scheduling": lambda: priority_scheduling(processes),
    }

    all_results = {}
    for name, fn in algorithms.items():
        print(f"\n{BOLD}{CYAN}  ── Running {name} ──{RESET}")
        results, gantt = fn()
        print_gantt_chart(gantt, title=f"{name} — Gantt Chart")
        print_results_table(results, title=f"{name} — Results")
        all_results[name] = results

    comparison = build_comparison(all_results)
    print_comparison_table(comparison)


def main():
    clear()
    banner()

    use_sample = ask_use_sample()

    if use_sample:
        processes = load_sample_processes()
        show_sample_info(processes)
        time_quantum = 3  # default quantum for sample
        print(f"  {CYAN}(Using Time Quantum = {time_quantum} for Round Robin){RESET}\n")
    else:
        processes    = get_processes()
        time_quantum = None  # will be asked when needed

    while True:
        choice = get_algorithm_choice()

        if choice == 6:
            print(f"\n  {GREEN}Thank you for using the CPU Scheduling Simulator!{RESET}\n")
            break

        if choice == 3 and time_quantum is None:
            time_quantum = get_time_quantum()

        if choice == 5 and time_quantum is None:
            time_quantum = get_time_quantum()

        if choice == 1:
            run_single("FCFS", processes)
        elif choice == 2:
            run_single("SJF", processes)
        elif choice == 3:
            run_single("Round Robin", processes, time_quantum)
        elif choice == 4:
            run_single("Priority Scheduling", processes)
        elif choice == 5:
            run_all(processes, time_quantum)

        input(f"\n  {YELLOW}Press Enter to continue...{RESET}")
        clear()
        banner()
        if use_sample:
            show_sample_info(processes)


if __name__ == "__main__":
    main()
