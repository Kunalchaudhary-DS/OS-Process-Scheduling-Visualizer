# OS Process Scheduling Visualizer & Performance Analyzer

A Python + Streamlit capstone project that simulates four CPU scheduling algorithms:
- First Come First Served (FCFS)
- Shortest Job First (SJF, non-preemptive)
- Priority Scheduling (non-preemptive; smaller number means higher priority)
- Round Robin (preemptive)

## Features
- Editable process table (PID, arrival time, burst time, priority)
- Gantt-style execution timelines
- Waiting, turnaround and response time per process
- Average-metric comparison across algorithms
- Workload-specific recommendation based on lowest average waiting time
- Input validation, CPU idle-time handling and CSV export

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (recommended).
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the app:
   `streamlit run app.py`

## Scheduling definitions
- Turnaround Time = Completion Time - Arrival Time
- Waiting Time = Turnaround Time - Burst Time
- Response Time = First CPU Start Time - Arrival Time

## Important assumptions
- FCFS, SJF and Priority are non-preemptive.
- Round Robin uses the selected time quantum.
- Smaller priority values represent higher priority.
- The recommendation compares average waiting time for the entered workload; it is not a universal claim that one algorithm is always best.

## Suggested group division (3 members)
- Member 1: scheduling algorithms and metric calculations
- Member 2: Streamlit interface, Gantt charts and comparison visuals
- Member 3: test cases, validation, documentation and demonstration

All members should understand the complete implementation for the viva.

## Suggested test cases
1. All processes arrive at time 0.
2. Processes arrive at different times.
3. CPU has an idle interval before the first process arrives.
4. Round Robin with quantum 1.
5. One process only.
6. A process with a high priority (priority value 0).
7. Invalid input: duplicate PID, negative arrival time, or zero burst time.
