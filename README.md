# Hermes Agent Experimentation



## Overview



A hands-on exploration of Hermes Agent, an AI agent framework. This repository documents experiments involving agent configuration, tool execution, file operations, system monitoring, and reusable skills.



The experiments were conducted on Windows using an API-connected Hermes Agent.



## Objectives



- Install and configure Hermes Agent.

- Explore CLI commands and built-in capabilities.

- Understand agent-assisted file operations.

- Experiment with multi-step task execution.

- Explore reusable skills and the SKILL.md format.

- Develop a Python-based system monitoring experiment.



## Experiments



### 1. File Operations and Log Management



Explored agent-assisted file operations:



- Created five text files.

- Read and combined file contents.

- Generated system-status logs.

- Merged multiple logs into Markdown files.



**Outputs:**

- `combined.md`

- `merged_logs.md`



### 2. System Resource Monitoring



Developed a Python monitoring script using `psutil`.



Features:

- Disk usage monitoring.

- RAM utilization monitoring.

- Three consecutive measurements.

- CSV data export.

- Automated text report generation.

- Output file existence verification.



**Outputs:**

- `check_metrics.py`

- `sample_metrics.csv`



## Hermes Agent Concepts Explored



- LLM provider configuration.

- Terminal and file-system tools.

- Human approval before command execution.

- Agent memory.

- Reusable skills.

- SKILL.md structure.

- Progressive disclosure.



## Technologies



- Hermes Agent

- Python

- PowerShell

- psutil

- CSV

- Markdown



## Repository Structure


```text
hermes-agent-experimentation/
|-- README.md
|-- requirements.txt
|-- .gitignore
|-- experiments/
|   |-- file-operations/
|   |-- system-monitoring/
|-- screenshots/
|-- documentation/
```


## Future Work



- Integrating Hermes Agent with MCP servers.

- Developing custom MCP tools.

- Exploring agent security and schema validation.

- Evaluating agent behavior across multiple sessions.



## Learning Outcomes



Gained practical experience with AI agent configuration, tool execution, file management, system monitoring, and reusable agent skills.



**Note:** This repository documents experiments performed using Hermes Agent. It is not an implementation of the Hermes framework itself.



