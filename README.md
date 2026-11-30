# UNIT-3-PYTHON-PROJECT
The Server Log Analyzer is a Python project that reads and processes server log files, identifies ERROR and CRITICAL events, and generates a detailed incident report. It uses file handling, custom functions, lambda expressions, filtering, and exception handling to calculate incident statistics, track timestamps etc

The "Server Log Analyzer" Tool — Comprehensive Project Description
1. Problem Statement & Real-World Scenario
In production IT environments, web servers, databases, and background services continuously append operational events—ranging from routine INFO messages and WARNING alerts to severe ERROR and CRITICAL system failures—into plain-text log files. Manually scanning thousands of log entries every day is slow and error-prone.  
The Server Log Analyzer automates this administrative workflow. Given a daily log file (server_logs.txt), the script safely validates the file location, filters out low-priority noise, extracts critical failure events, calculates key incident metrics, and generates an executive-ready summary report (error_report.txt).  
2. Core Objectives
Automated Log Parsing: Convert unstructured single-line text entries into structured Python dictionaries containing distinct date, time, timestamp, severity status, and message fields.  
Targeted Incident Filtering: Isolate only high-severity (ERROR and CRITICAL) records using functional programming constructs.  
Statistical Aggregation: Compute the total incident count, break down counts by severity level, and identify the exact timestamps of the earliest and latest failures.  
Crash-Proof File Operations: Prevent unhandled runtime exceptions when files are missing or access is restricted, ensuring graceful error reporting.  
3. Technical Architecture & Unit 3 Concepts Applied
The project brings together four core Unit 3 (Advanced Basics) Python concepts into a cohesive utility:  
OS-Independent Path Management (os.path)
Uses os.path.dirname() and os.path.join() to dynamically construct file paths relative to the script's location rather than hardcoding directory strings.  
Uses os.path.exists() to perform pre-flight checks on target files before attempting I/O operations.  
Context-Managed File I/O (with open(...))
Employs with open() blocks for both reading (server_logs.txt) and writing (error_report.txt), guaranteeing that file descriptors are closed automatically even if an interruption occurs mid-operation.  
Structured Exception Handling (try...except)
Wraps file-access logic inside try...except blocks explicitly catching FileNotFoundError and PermissionError. Instead of crashing with a Python traceback, the tool prints clear diagnostic notices to the console.  
Modular Functions & Functional Programming
parse_log_line(line): Strips leading/trailing whitespace via .strip(), ignores empty or malformed records, and uses .split(" ", 3) so multi-word error descriptions remain intact as a single message string.  
filter() + lambda: Uses an inline anonymous function (lambda) inside Python's built-in filter() to retain only entries whose status matches ERROR or CRITICAL.  
generate_report(data): Uses built-in functions len(), min(), and max() on extracted timestamps and severity lists to assemble a clean, aligned ASCII report.  
4. Step-by-Step Execution Flow
1. Initialization & Path Resolution: The program resolves the directory path of log_analyzer.py and builds full paths for the input log file and output report file.  
2. File Verification & Ingestion: It checks whether server_logs.txt exists, opens it safely, and passes every line through parse_log_line().  
3. Data Sanitization & Filtering: Any None values returned from blank lines are discarded, and the lambda filter extracts only ERROR and CRITICAL events.  
4. Metric Computation & Export: generate_report() calculates total incidents (4 in the sample dataset: 2 ERROR and 2 CRITICAL), finds the first (08:12:03) and latest (09:02:51) failure timestamps, and writes the numbered incident breakdown to error_report.txt.  
5. Fault-Tolerance Verification: A second test run attempts to process a non-existent file (missing_logs.txt), demonstrating that the FileNotFoundError handler catches the issue cleanly and informs the user.  
5. Key Advantages & Extensibility
Zero External Dependencies: Built entirely with Python's standard library (os and built-in functions), making it immediately portable across Windows, Linux, and macOS servers without installing third-party packages.  
Scalable Foundation: The modular separation between parsing (parse_log_line), filtering, and formatting (generate_report) allows easy future upgrades—such as exporting reports to CSV/JSON, filtering by custom date ranges, or sending email alerts when CRITICAL counts exceed a threshold.  