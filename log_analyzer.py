"""Server Log Analyzer Tool — Unit 3."""
import os

SAMPLE_LOGS = """2026-11-30 08:00:12 INFO Server startup initiated successfully
2026-11-30 08:05:45 WARNING High memory usage detected (82%)
2026-11-30 08:12:03 ERROR Failed to connect to database instance DB_01
2026-11-30 08:15:22 INFO User authentication service active
2026-11-30 08:23:10 CRITICAL Kernel panic: Out of memory on worker node 4
2026-11-30 08:30:00 ERROR Timeout waiting for API response from /v1/payments
2026-11-30 08:45:19 WARNING Disk space low on /var/log (12% remaining)
2026-11-30 09:02:51 CRITICAL Primary storage array offline - immediate intervention required
2026-11-30 09:10:14 INFO Automated backup completed
"""

def create_sample_log_file(filepath):
    """Create sample input if it does not already exist."""
    if not os.path.exists(filepath):
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(SAMPLE_LOGS)

def parse_log_line(line):
    """Parse date, time, status and message; return None for malformed lines."""
    cleaned_line = line.strip()
    if not cleaned_line:
        return None
    parts = cleaned_line.split(" ", 3)
    if len(parts) < 4:
        return None
    return {
        "date": parts[0],
        "time": parts[1],
        "timestamp": parts[0] + " " + parts[1],
        "status": parts[2].upper(),
        "message": parts[3],
    }

def filter_critical_logs(parsed_logs):
    """Keep only ERROR and CRITICAL entries using filter and lambda."""
    return list(filter(lambda entry: entry["status"] in ("ERROR", "CRITICAL"), parsed_logs))

def generate_report(data):
    """Return formatted summary of high-severity incidents."""
    total_issues = len(data)
    report_lines = ["=" * 55, "SERVER LOG ANALYSIS SUMMARY REPORT", "=" * 55,
                    f"Total Critical/Error Logs Found : {total_issues}"]
    if total_issues > 0:
        timestamps = [entry["timestamp"] for entry in data]
        report_lines.extend([
            f"ERROR Count                     : {sum(e['status'] == 'ERROR' for e in data)}",
            f"CRITICAL Count                  : {sum(e['status'] == 'CRITICAL' for e in data)}",
            f"First Incident Timestamp        : {min(timestamps)}",
            f"Latest Incident Timestamp       : {max(timestamps)}",
            "-" * 55, "DETAILED INCIDENT LOGS:"
        ])
        for index, entry in enumerate(data, start=1):
            report_lines.append(
                f"{index}. [{entry['timestamp']}] [{entry['status']}] {entry['message']}"
            )
    else:
        report_lines.append("No ERROR or CRITICAL incidents detected in log file.")
    report_lines.append("=" * 55)
    return "\n".join(report_lines) + "\n"

def analyze_server_logs(input_filename="server_logs.txt", output_filename="error_report.txt"):
    """Analyze input logs and save an audit report; return success boolean."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, "data", input_filename)
    output_path = os.path.join(base_dir, "data", output_filename)
    if not os.path.exists(input_path):
        print(f"[Notice] File check failed: '{input_filename}' does not exist at {input_path}.")
        print(f"Error: Could not find '{input_filename}'. Please verify the file name and ensure it is placed in the data directory.")
        return False
    try:
        parsed_logs = []
        with open(input_path, "r", encoding="utf-8") as file:
            for line in file:
                parsed = parse_log_line(line)
                if parsed is not None:
                    parsed_logs.append(parsed)
        critical_logs = filter_critical_logs(parsed_logs)
        report = generate_report(critical_logs)
        with open(output_path, "w", encoding="utf-8") as file:
            file.write(report)
        print(f"Success! Analysis complete. Report saved to '{output_filename}'.")
        print(f"Total ERROR/CRITICAL events recorded: {len(critical_logs)}")
        return True
    except FileNotFoundError as exc:
        print(f"Error: File not found: {exc}")
    except PermissionError as exc:
        print(f"Error: Permission denied: {exc}")
    except OSError as exc:
        print(f"Error: File operation failed: {exc}")
    return False

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(os.path.join(base, "data"), exist_ok=True)
    create_sample_log_file(os.path.join(base, "data", "server_logs.txt"))
    analyze_server_logs()
