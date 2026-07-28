import streamlit as st
import pandas as pd
import plotly.express as px

from modules.process import Process
from modules.fcfs import fcfs
from modules.sjf import sjf
from modules.round_robin import round_robin
from modules.priority_scheduling import priority_scheduling
from utils.metrics import compute_averages
from utils.metrics import compute_advanced_metrics
from utils.file_handler import load_from_csv

import time


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CPU Scheduling Dashboard",
    page_icon="🖥",
    layout="wide"
)

st.markdown("""
<style>
.header-box {
    text-align: center;
    padding: 20px;
    border-radius: 15px;
    background: linear-gradient(90deg, #0F172A, #1E293B);
    box-shadow: 0px 0px 20px rgba(0, 173, 181, 0.3);
    margin-bottom: 20px;
}

.main-title {
    font-size: 40px;
    font-weight: bold;
    background: linear-gradient(90deg, #00ADB5, #3B82F6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.sub-title {
    font-size: 20px;
    color: #E2E8F0;
    margin-top: 10px;
}

.desc {
    font-size: 14px;
    color: #94A3B8;
    margin-top: 10px;
}
</style>

<div class="header-box">
    <div class="main-title">🖥 CPU Scheduling Simulator Dashboard</div>
    <div class="sub-title"> Operating System CPU Scheduling Simulator</div>
    <div class="desc">
        Visualizing how CPU scheduling algorithms execute processes and impact performance.
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------- SESSION STORAGE ----------------

if "processes" not in st.session_state:
    st.session_state.processes = []

# ---------------- SIDEBAR INPUT ----------------

st.sidebar.header("Add Process")

arrival = st.sidebar.number_input("Arrival Time", min_value=0, value=0)
burst = st.sidebar.number_input("Burst Time", min_value=1, value=1)
priority = st.sidebar.number_input("Priority", min_value=1, value=1)

pid = f"P{len(st.session_state.processes)+1}"

if st.sidebar.button("Add Process"):
    p = Process(pid, arrival, burst, priority)
    st.session_state.processes.append(p)

if st.sidebar.button("Clear Processes"):
    st.session_state.processes = []

uploaded_file = st.sidebar.file_uploader("Upload CSV")

if uploaded_file:
    processes = load_from_csv(uploaded_file)
    st.session_state.processes = processes
# ---------------- PROCESS TABLE ----------------

st.markdown("## Current Process Queue")

data = []

for p in st.session_state.processes:
    data.append({
        "PID": p.pid,
        "Arrival Time": p.arrival_time,
        "Burst Time": p.burst_time,
        "Priority": p.priority
    })

df = pd.DataFrame(data)

if df.empty:
    st.info("No processes added yet. Add processes from the sidebar.")
else:
    st.dataframe(df, use_container_width=True)

# ---------------- ALGORITHM SELECT ----------------

st.sidebar.header("Scheduling")

algorithm = st.sidebar.selectbox(
    "Choose Algorithm",
    ["FCFS", "SJF", "Round Robin", "Priority", "Compare All"]
)

time_quantum = st.sidebar.number_input(
    "Time Quantum (Round Robin)",
    min_value=1,
    value=2
)

algo_info = {
    "FCFS": "Executes processes in arrival order.",
    "SJF": "Selects shortest job first.",
    "Round Robin": "Each process gets fixed time quantum.",
    "Priority": "Process with highest priority executes first."
}

if algorithm in algo_info:
    st.info(algo_info[algorithm])

# ---------------- RUN BUTTON ----------------

if st.sidebar.button("Run Scheduler"):

    processes = st.session_state.processes
    for p in processes:
        p.reset()

    if len(processes) == 0:
        st.warning("Please add at least one process.")
        st.stop()

    # ---------------- COMPARE ALL ----------------

    if algorithm == "Compare All":

        fcfs_res, _ = fcfs(processes)
        sjf_res, _ = sjf(processes)
        rr_res, _ = round_robin(processes, time_quantum)
        pr_res, _ = priority_scheduling(processes)

        fcfs_avg = compute_averages(fcfs_res)
        sjf_avg = compute_averages(sjf_res)
        rr_avg = compute_averages(rr_res)
        pr_avg = compute_averages(pr_res)

        compare_data = [
            {"Algorithm": "FCFS",
             "Avg Waiting Time": fcfs_avg["avg_wt"],
             "Avg Turnaround Time": fcfs_avg["avg_tat"]},

            {"Algorithm": "SJF",
             "Avg Waiting Time": sjf_avg["avg_wt"],
             "Avg Turnaround Time": sjf_avg["avg_tat"]},

            {"Algorithm": "Round Robin",
             "Avg Waiting Time": rr_avg["avg_wt"],
             "Avg Turnaround Time": rr_avg["avg_tat"]},

            {"Algorithm": "Priority",
             "Avg Waiting Time": pr_avg["avg_wt"],
             "Avg Turnaround Time": pr_avg["avg_tat"]}
        ]

        compare_df = pd.DataFrame(compare_data)

        st.subheader("Algorithm Comparison")
        st.dataframe(compare_df, use_container_width=True)

        fig = px.bar(
            compare_df,
            x="Algorithm",
            y=["Avg Waiting Time", "Avg Turnaround Time"],
            barmode="group",
            title="CPU Scheduling Algorithm Comparison"
        )

        st.plotly_chart(fig, use_container_width=True)

        best_algo = compare_df.loc[
            compare_df["Avg Waiting Time"].idxmin()
        ]["Algorithm"]

        st.success(f"🏆 Best Algorithm based on Waiting Time: {best_algo}")

    # ---------------- SINGLE ALGORITHM ----------------

    else:

        if algorithm == "FCFS":
            results, gantt = fcfs(processes)

        elif algorithm == "SJF":
            results, gantt = sjf(processes)

        elif algorithm == "Round Robin":
            results, gantt = round_robin(processes, time_quantum)

        elif algorithm == "Priority":
            results, gantt = priority_scheduling(processes)

        # ---------------- RESULT TABLE ----------------

        st.subheader(" Scheduling Results")

        result_df = pd.DataFrame(results)
        st.dataframe(result_df, use_container_width=True)

        st.download_button(
            "Download Results CSV",
            result_df.to_csv(index=False),
            file_name="results.csv"
        )

        # ---------------- METRICS ----------------

        avg = compute_averages(results)

        st.markdown("## ⚙ Performance Metrics")

        avg = compute_averages(results)
        adv = compute_advanced_metrics(results, gantt)

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Avg Waiting Time", avg["avg_wt"])
        col2.metric("Avg Turnaround Time", avg["avg_tat"])
        col3.metric("CPU Utilization (%)", adv["cpu_utilization"])
        col4.metric("Throughput", adv["throughput"])

# ---------------- GANTT CHART ----------------
        st.subheader("⏱ Animated Gantt Chart")

        if gantt:

            placeholder = st.empty()
            gantt_data = []

            # 🔄 Animation loop
            for pid, start, finish in gantt:

                gantt_data.append({
                    "Process": pid,
                    "Start": start,
                    "Finish": finish
                })

                df = pd.DataFrame(gantt_data)
                df["Duration"] = df["Finish"] - df["Start"]

                fig = px.bar(
                    df,
                    x="Duration",
                    y=[0]*len(df),
                    base="Start",
                    orientation="h",
                    color="Process",
                    text="Process",
                    title="CPU Scheduling Animation"
                )

                fig.update_traces(
                    textposition="inside",
                    insidetextanchor="middle"
                )

                fig.update_layout(
                    yaxis=dict(showticklabels=False),
                    height=300
                )

                placeholder.plotly_chart(fig, use_container_width=True)

                time.sleep(0.8)  # ⏳ animation speed

            # ✅ FINAL GANTT DATAFRAME (AFTER LOOP)
            gantt_df = pd.DataFrame(gantt_data)

            # ---------------- EXECUTION TIMELINE ----------------

            st.subheader("Process Execution Timeline")

            timeline_fig = px.scatter(
                gantt_df,
                x="Start",
                y="Process",
                color="Process",
                size=[5]*len(gantt_df),
                title="Process Execution Points"
            )

            st.plotly_chart(timeline_fig, use_container_width=True)

        else:
            st.warning("No Gantt data available.")