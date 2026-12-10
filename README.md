<div align="center">

# System Resource Monitor

A lightweight desktop app that shows live CPU, RAM, Disk and process information with a modern dark interface.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter-22d3ee)
![psutil](https://img.shields.io/badge/Data-psutil-4ADE80)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow)

*Operating Systems mini project*

</div>

---

## Screenshots

<p align="center">
  <img src="screenshots/dashboard.png" alt="Dashboard" width="48%">
  <img src="screenshots/processes.png" alt="Processes table" width="48%">
</p>

---

## About

System Resource Monitor reads resource information directly from the operating system and shows it in one window. It was built as a mini project for the **Operating Systems** course, to connect concepts like processes, CPU utilization and memory management with a real application.

The program does not calculate usage by itself. It asks the operating system through the [psutil](https://github.com/giampaolo/psutil) library, which reads the data from the system.

## Features

- **Live dashboard** with CPU, RAM and Disk cards that refresh every second
- **Color warnings**: the value changes color at 70% (warning) and 90% (danger)
- **CPU graph** for the last 60 seconds
- **Processes table** with PID, name, CPU %, RAM (MB) and status
- **Sorting** by clicking any column header
- **Search** by process name or PID
- **Kill process** button with a confirmation message
- **Protected processes**: critical system processes and the program itself cannot be terminated
- **Dark theme** built with CustomTkinter

## Operating System Concepts

| Concept | Where it appears in the project |
|---|---|
| Process and PID | Every row in the processes table |
| Process states | The Status column (running, sleeping, ...) |
| CPU utilization | CPU card and the 60 second graph |
| Memory management | RAM card and the per-process RSS value |
| Disk usage | Disk card |
| System calls | psutil reads data from the kernel through the OS |
| Process termination | The Kill button |

## Project Structure

```
system_resource_monitor/
├── main.py            # starts the app
├── monitor.py         # reads data from the system (psutil), no GUI code
├── gui.py             # window, cards, graph and processes table
├── config.py          # colors, refresh time, warning levels
├── requirements.txt   # dependencies
└── README.md
```

Data collection (`monitor.py`) is separated from the interface (`gui.py`), so each part can be tested and changed on its own.

## Getting Started

### Requirements

- Python 3.10 or newer
- Windows (developed and tested on Windows)

### Installation

```bash
git clone https://github.com/<your-username>/system-resource-monitor.git
cd system-resource-monitor
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

> Some processes can only be terminated when the program runs as administrator.

## How It Works

1. `monitor.py` asks the OS for CPU, RAM, Disk and process data using psutil.
2. `gui.py` updates the interface every second using `after()`, so the window never freezes.
3. The processes table is refreshed less often than the cards, because reading hundreds of processes takes more time.
4. Processes that disappear or deny access during reading are skipped instead of crashing the app.

## Built With

- [Python](https://www.python.org/)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)
- [psutil](https://github.com/giampaolo/psutil)

## Author

**Rakan**  
AI student, University of Bisha

## License

This project is licensed under the MIT License.