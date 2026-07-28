# CPU Scheduling Algorithm Simulator

### with Performance Analysis

**Operating Systems Mini Project | Python | CLI + GUI Support**

---

## 📌 Project Overview

This project is a CPU scheduling simulator that demonstrates how different scheduling algorithms work in an operating system.

It allows users to input processes manually or through a CSV file and then executes scheduling algorithms to analyze performance using standard metrics.

The simulator provides:

* Gantt chart visualization
* Process-wise results
* Performance comparison between algorithms

---

## ⚙️ Algorithms Implemented

| Algorithm                     | Type           | Description                                                |
| ----------------------------- | -------------- | ---------------------------------------------------------- |
| FCFS (First Come First Serve) | Non-preemptive | Executes processes in arrival order                        |
| SJF (Shortest Job First)      | Non-preemptive | Selects process with shortest burst time                   |
| Round Robin                   | Preemptive     | Uses fixed time quantum for fair execution                 |
| Priority Scheduling           | Non-preemptive | Executes based on priority (lower value = higher priority) |

---

## 📁 Project Structure

```
cpu_scheduler/
│
├── gui.py                    # Streamlit GUI dashboard
├── main.py                   # CLI-based execution
├── test_scheduler.py         # Test cases for validation
├── README.md
├── requirements.txt
│
├── modules/
│   ├── process.py
│   ├── fcfs.py
│   ├── sjf.py
│   ├── round_robin.py
│   └── priority_scheduling.py
│
├── utils/
│   ├── input_handler.py
│   ├── visualization.py
│   ├── metrics.py
│   └── file_handler.py
```

---

## 🚀 How to Run

### ▶ CLI Mode

```bash
python main.py
```

### ▶ GUI Mode (Recommended)

```bash
streamlit run gui.py
```

---

## 📥 CSV Input Format

You can upload a CSV file with the following format:

```
pid,arrival_time,burst_time,priority
P1,0,6,2
P2,1,8,1
P3,2,7,3
P4,3,3,2
```

---

## 📊 Performance Metrics

| Metric                | Description                       |
| --------------------- | --------------------------------- |
| Completion Time (CT)  | Time when process finishes        |
| Turnaround Time (TAT) | CT − Arrival Time                 |
| Waiting Time (WT)     | TAT − Burst Time                  |
| CPU Utilization       | Percentage of CPU busy time       |
| Throughput            | Processes completed per unit time |

---

## 🖥 Features

* Interactive GUI using Streamlit
* CSV file input support
* Gantt chart visualization
* Algorithm comparison dashboard
* Export results as CSV
* Handles CPU idle time

---

## 🧪 Testing

Basic test cases are included to verify correctness of each algorithm:

```bash
python test_scheduler.py
```

---

## 🎓 Project Summary (For Viva)

> This project simulates CPU scheduling algorithms and compares their performance using metrics like waiting time, turnaround time, CPU utilization, and throughput. It also provides visualization through Gantt charts and supports both manual and CSV-based input.

---

## 👥 Team Contribution

* Algorithm Implementation
* GUI Development
* Metrics & Analysis
* Testing & Validation

---

## 💡 Notes

* Implemented using pure Python (no heavy dependencies)
* Designed for educational and demonstration purposes
* Works on Windows, Linux, and macOS

---
