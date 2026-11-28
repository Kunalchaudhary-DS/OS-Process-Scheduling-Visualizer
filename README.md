# OS Process Scheduling Visualizer & Performance Analyzer

An interactive, web-based Operating Systems project that simulates CPU scheduling algorithms, visualizes process execution through Gantt charts, and compares scheduling performance using standard evaluation metrics.

Built using **Python, Streamlit, Plotly, and Pandas**.

## Overview

CPU scheduling is one of the core concepts of an Operating System. Different scheduling algorithms determine how processes are allocated CPU time, directly affecting system performance.

This project provides an interactive environment to understand, simulate, and compare different CPU scheduling algorithms. Users can enter process details, execute scheduling simulations, visualize execution timelines, and analyze performance metrics.

## Features

- **Multiple Scheduling Algorithms:** Supports four commonly used CPU scheduling algorithms.
- **Gantt Chart Visualization:** Displays the execution order and timeline of processes.
- **Performance Analysis:** Calculates waiting time, turnaround time, and response time.
- **Algorithm Comparison:** Compares average performance metrics across scheduling algorithms.
- **Algorithm Recommendation:** Identifies the algorithm with the lowest average waiting time for the given workload.
- **Interactive Interface:** Allows users to enter process details and configure simulations.
- **CSV Export:** Export scheduling results for further analysis.
- **Input Validation:** Handles invalid process inputs and scheduling constraints.
- **CPU Idle Time Handling:** Represents idle CPU periods in the execution timeline.

## Scheduling Algorithms Implemented

| Algorithm | Type | Description |
|---|---|---|
| FCFS | Non-preemptive | Executes processes in order of arrival. |
| SJF | Non-preemptive | Selects the available process with the shortest burst time. |
| Priority Scheduling | Non-preemptive | Executes the available process with the highest priority. |
| Round Robin | Preemptive | Allocates CPU time using a fixed time quantum. |

**Priority convention:** A smaller priority number represents a higher priority.

## Performance Metrics

The application calculates the following metrics for every process:

- **Waiting Time:** Total time a process spends waiting in the ready queue.
- **Turnaround Time:** Total time between process arrival and completion.
- **Response Time:** Time between process arrival and its first CPU execution.
- **Average Waiting Time:** Average waiting time across all processes.
- **Average Turnaround Time:** Average turnaround time across all processes.
- **Average Response Time:** Average response time across all processes.

The application compares these metrics to help users understand the strengths and trade-offs of different scheduling algorithms.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming and scheduling logic |
| Streamlit | Interactive web application |
| Plotly | Gantt charts and performance visualizations |
| Pandas | Data handling and analysis |

## Project Structure

```text
OS-Process-Scheduling-Visualizer/
│
├── app.py                 # Main application
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
├── .gitignore             # Git ignored files
│
└── venv/                  # Local virtual environment (not uploaded)
```

## Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Kunalchaudhary-DS/OS-Process-Scheduling-Visualizer.git
```

### 2. Navigate to the Project Directory

```bash
cd OS-Process-Scheduling-Visualizer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## How to Use

1. Launch the application.
2. Enter the process details, including Process ID, Arrival Time, Burst Time, and Priority.
3. Configure the Round Robin time quantum when required.
4. Select the scheduling algorithms you want to simulate.
5. Run the simulation.
6. Explore the Gantt charts and process execution timelines.
7. Compare average waiting, turnaround, and response times.
8. Export the results as a CSV file if needed.

## Learning Outcomes

Through this project, we explored and implemented:

- CPU scheduling and process management.
- Preemptive and non-preemptive scheduling.
- Process arrival and burst time calculations.
- Ready queue management.
- Context switching concepts.
- Gantt chart-based process visualization.
- Performance evaluation of scheduling algorithms.

## Future Enhancements

- Shortest Remaining Time First (SRTF).
- Preemptive Priority Scheduling.
- Multilevel Queue Scheduling.
- Multilevel Feedback Queue Scheduling.
- Context switching overhead simulation.
- Process execution animations.
- Additional performance metrics and analysis.

## Project Information

**Project Name:** OS Process Scheduling Visualizer & Performance Analyzer

**Domain:** Operating Systems

**Category:** Academic / Educational Project

**Language:** Python

**Interface:** Streamlit

**Repository:** [GitHub – OS Process Scheduling Visualizer](https://github.com/Kunalchaudhary-DS/OS-Process-Scheduling-Visualizer)

---

*Developed as an academic project to demonstrate CPU scheduling concepts through interactive simulation and performance analysis.*
