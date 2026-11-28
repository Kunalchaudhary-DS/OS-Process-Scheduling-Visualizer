import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="OS Process Scheduling Visualizer", page_icon="⚙️", layout="wide")

st.markdown("""
<style>
    .main {background-color: #0e1117;}
    div[data-testid="stMetric"] {
        background: #171b24; border: 1px solid #2b3240;
        padding: 14px; border-radius: 12px;
    }
    .block-container {padding-top: 1.5rem;}
</style>
""", unsafe_allow_html=True)

st.title("⚙️ OS Process Scheduling Visualizer")
st.caption("An interactive simulator for CPU scheduling algorithms and performance analysis.")

DEFAULT_PROCESSES = pd.DataFrame({
    "PID": ["P1", "P2", "P3", "P4"],
    "Arrival Time": [0, 1, 2, 3],
    "Burst Time": [7, 4, 2, 5],
    "Priority": [2, 1, 3, 2],
})

def validate_processes(frame):
    if frame.empty:
        return "Add at least one process."
    if frame["PID"].astype(str).str.strip().eq("").any():
        return "PID values cannot be empty."
    if frame["PID"].duplicated().any():
        return "Each PID must be unique."
    for column in ["Arrival Time", "Burst Time", "Priority"]:
        if frame[column].isna().any():
            return f"{column} cannot be empty."
        if (frame[column] < 0).any():
            return f"{column} cannot be negative."
    if (frame["Burst Time"] <= 0).any():
        return "Burst Time must be greater than zero."
    return None

def finish_row(process, start, completion, first_start):
    turnaround = completion - process["Arrival Time"]
    waiting = turnaround - process["Burst Time"]
    response = first_start - process["Arrival Time"]
    return {
        "PID": process["PID"],
        "Arrival": process["Arrival Time"],
        "Burst": process["Burst Time"],
        "Priority": process["Priority"],
        "Start": first_start,
        "Completion": completion,
        "Turnaround": turnaround,
        "Waiting": waiting,
        "Response": response,
    }

def run_non_preemptive(processes, mode):
    pending = processes.to_dict("records")
    timeline, results = [], []
    clock = 0
    while pending:
        ready = [p for p in pending if p["Arrival Time"] <= clock]
        if not ready:
            next_arrival = min(p["Arrival Time"] for p in pending)
            timeline.append({"Task": "Idle", "Start": clock, "Finish": next_arrival})
            clock = next_arrival
            ready = [p for p in pending if p["Arrival Time"] <= clock]

        if mode == "FCFS":
            chosen = min(ready, key=lambda p: (p["Arrival Time"], p["PID"]))
        elif mode == "SJF":
            chosen = min(ready, key=lambda p: (p["Burst Time"], p["Arrival Time"], p["PID"]))
        else:
            chosen = min(ready, key=lambda p: (p["Priority"], p["Arrival Time"], p["PID"]))

        start = clock
        clock += chosen["Burst Time"]
        timeline.append({"Task": chosen["PID"], "Start": start, "Finish": clock})
        results.append(finish_row(chosen, start, clock, start))
        pending.remove(chosen)
    return timeline, pd.DataFrame(results)

def run_round_robin(processes, quantum):
    jobs = processes.to_dict("records")
    jobs.sort(key=lambda p: (p["Arrival Time"], p["PID"]))
    remaining = {p["PID"]: p["Burst Time"] for p in jobs}
    first_start, completion = {}, {}
    timeline, ready = [], []
    clock, index = 0, 0

    while len(completion) < len(jobs):
        while index < len(jobs) and jobs[index]["Arrival Time"] <= clock:
            ready.append(jobs[index])
            index += 1

        if not ready:
            next_arrival = jobs[index]["Arrival Time"]
            timeline.append({"Task": "Idle", "Start": clock, "Finish": next_arrival})
            clock = next_arrival
            continue

        current = ready.pop(0)
        pid = current["PID"]
        if pid not in first_start:
            first_start[pid] = clock

        run_for = min(quantum, remaining[pid])
        start = clock
        clock += run_for
        remaining[pid] -= run_for
        timeline.append({"Task": pid, "Start": start, "Finish": clock})

        while index < len(jobs) and jobs[index]["Arrival Time"] <= clock:
            ready.append(jobs[index])
            index += 1

        if remaining[pid] > 0:
            ready.append(current)
        else:
            completion[pid] = clock

    rows = []
    by_pid = {p["PID"]: p for p in jobs}
    for p in jobs:
        rows.append(finish_row(p, first_start[p["PID"]], completion[p["PID"]], first_start[p["PID"]]))
    return timeline, pd.DataFrame(rows)

def timeline_chart(timeline, title):
    chart_data = []
    for item in timeline:
        chart_data.append({
            "Process": item["Task"],
            "Start": item["Start"],
            "Duration": item["Finish"] - item["Start"],
            "Finish": item["Finish"],
            "Label": f'{item["Task"]}  ({item["Start"]}–{item["Finish"]})'
        })
    fig = px.bar(
        pd.DataFrame(chart_data), x="Duration", y="Process", base="Start",
        orientation="h", text="Label", hover_data=["Start", "Finish"],
        title=title, color="Process"
    )
    fig.update_layout(
        height=max(250, 95 + 65 * len(set(x["Task"] for x in timeline))),
        xaxis_title="CPU Time", yaxis_title="",
        showlegend=False, plot_bgcolor="#171b24", paper_bgcolor="#171b24",
        font_color="#f3f4f6", margin=dict(l=20, r=20, t=55, b=35)
    )
    fig.update_traces(textposition="inside", insidetextanchor="middle")
    return fig

if "processes" not in st.session_state:
    st.session_state.processes = DEFAULT_PROCESSES.copy()

with st.sidebar:
    st.header("Simulation settings")
    quantum = st.number_input("Round Robin time quantum", min_value=1, max_value=100, value=2)
    st.markdown("---")
    st.caption("Priority convention: smaller number = higher priority.")
    if st.button("Load sample data", use_container_width=True):
        st.session_state.processes = DEFAULT_PROCESSES.copy()
        st.rerun()

st.subheader("1. Process input")
st.write("Edit the sample processes or add your own workload.")
edited = st.data_editor(
    st.session_state.processes,
    num_rows="dynamic",
    use_container_width=True,
    key="process_editor",
    column_config={
        "PID": st.column_config.TextColumn("PID", help="Unique process identifier"),
        "Arrival Time": st.column_config.NumberColumn("Arrival Time", min_value=0, step=1),
        "Burst Time": st.column_config.NumberColumn("Burst Time", min_value=1, step=1),
        "Priority": st.column_config.NumberColumn("Priority", min_value=0, step=1),
    }
)
st.session_state.processes = edited

error = validate_processes(edited)
run_clicked = st.button("▶ Run all scheduling algorithms", type="primary", disabled=error is not None)

if error:
    st.warning(error)

if run_clicked:
    clean = edited.copy()
    for col in ["Arrival Time", "Burst Time", "Priority"]:
        clean[col] = clean[col].astype(int)

    outputs = {
        "FCFS": run_non_preemptive(clean, "FCFS"),
        "SJF": run_non_preemptive(clean, "SJF"),
        "Priority": run_non_preemptive(clean, "Priority"),
        "Round Robin": run_round_robin(clean, int(quantum)),
    }
    st.session_state.outputs = outputs
    st.session_state.last_quantum = int(quantum)

if "outputs" in st.session_state:
    outputs = st.session_state.outputs
    st.markdown("---")
    st.subheader("2. Scheduling results")

    summary = []
    for name, (_, result) in outputs.items():
        summary.append({
            "Algorithm": name,
            "Avg Waiting Time": result["Waiting"].mean(),
            "Avg Turnaround Time": result["Turnaround"].mean(),
            "Avg Response Time": result["Response"].mean(),
        })
    summary_df = pd.DataFrame(summary).round(2)
    best = summary_df.loc[summary_df["Avg Waiting Time"].idxmin()]

    c1, c2, c3 = st.columns(3)
    c1.metric("Best average waiting time", f'{best["Avg Waiting Time"]:.2f}')
    c2.metric("Best algorithm", best["Algorithm"])
    c3.metric("Processes simulated", len(edited))

    st.success(
        f'Based on this workload, **{best["Algorithm"]}** has the lowest average waiting time '
        f'({best["Avg Waiting Time"]:.2f} time units). This is a workload-specific result, '
        'not a universal ranking of scheduling algorithms.'
    )

    st.subheader("3. Algorithm comparison")
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
    metric_choice = st.selectbox(
        "Compare metric",
        ["Avg Waiting Time", "Avg Turnaround Time", "Avg Response Time"]
    )
    bar = px.bar(
        summary_df, x="Algorithm", y=metric_choice, color="Algorithm",
        text=metric_choice, title=f"{metric_choice} by algorithm"
    )
    bar.update_layout(showlegend=False, plot_bgcolor="#171b24", paper_bgcolor="#171b24",
                      font_color="#f3f4f6")
    st.plotly_chart(bar, use_container_width=True)

    st.subheader("4. Gantt charts")
    tabs = st.tabs(list(outputs.keys()))
    for tab, (name, (timeline, result)) in zip(tabs, outputs.items()):
        with tab:
            if name == "Round Robin":
                st.caption(f'Time quantum = {st.session_state.last_quantum}')
            st.plotly_chart(timeline_chart(timeline, f"{name} execution timeline"),
                            use_container_width=True)
            st.dataframe(result.round(2), use_container_width=True, hide_index=True)

    st.subheader("5. Download results")
    download_frames = []
    for name, (_, result) in outputs.items():
        temp = result.copy()
        temp.insert(0, "Algorithm", name)
        download_frames.append(temp)
    all_results = pd.concat(download_frames, ignore_index=True)
    st.download_button(
        "Download complete results as CSV",
        all_results.to_csv(index=False).encode("utf-8"),
        file_name="cpu_scheduling_results.csv",
        mime="text/csv"
    )

st.markdown("---")
st.caption("OS concepts: process scheduling • arrival and burst time • preemption • CPU idle time • scheduling metrics")
