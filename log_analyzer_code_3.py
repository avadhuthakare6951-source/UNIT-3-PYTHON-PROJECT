import os


def parse_log_line(line):
    """
    Takes a single log line string, strips whitespace, and splits it into
    date, time, status, and message components.
    """
    cleaned_line = line.strip()
    if not cleaned_line:
        return None

    # Split into at most 4 parts: Date, Time, Status, and the rest as Message
    parts = cleaned_line.split(" ", 3)
    if len(parts) < 4:
        return None

    return {
        "date": parts[0],
        "time": parts[1],
        "timestamp": f"{parts[0]} {parts[1]}",
        "status": parts[2].upper(),
        "message": parts[3],
    }


def generate_report(data):
    """
    Takes a list of filtered error/critical log dictionaries and returns
    a formatted summary report string.
    """
    total_issues = len(data)
    report_lines = [
        "=" * 55,
        "SERVER LOG ANALYSIS SUMMARY REPORT",
        "=" * 55,
        f"Total Critical/Error Logs Found : {total_issues}",
    ]

    if total_issues > 0:
        # Extract timestamps and severities using built-in min() and max()
        timestamps = [entry["timestamp"] for entry in data]
        earliest_issue = min(timestamps)
        latest_issue = max(timestamps)

        error_count = len([e for e in data if e["status"] == "ERROR"])
        critical_count = len([e for e in data if e["status"] == "CRITICAL"])

        report_lines.extend(
            [
                f"ERROR Count                     : {error_count}",
                f"CRITICAL Count                  : {critical_count}",
                f"First Incident Timestamp        : {earliest_issue}",
                f"Latest Incident Timestamp         : {latest_issue}",
                "-" * 55,
                "DETAILED INCIDENT LOGS:",
            ]
        )

        for idx, entry in enumerate(data, start=1):
            report_lines.append(
                f"{idx}. [{entry['timestamp']}] [{entry['status']}] {entry['message']}"
            )

    report_lines.append("=" * 55)
    return "\n".join(report_lines)


def analyze_logs(input_filename, output_filename):
    """
    Safely locates, reads, filters, and summarizes server log files with
    graceful exception handling.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, input_filename)
    output_path = os.path.join(base_dir, output_filename)

    try:
        if not os.path.exists(input_path):
            print(f"[Notice] File check failed: '{input_filename}' does not exist at {input_path}.")
            raise FileNotFoundError(f"Missing file: {input_path}")

        parsed_logs = []
        with open(input_path, "r", encoding="utf-8") as infile:
            for line in infile:
                parsed = parse_log_line(line)
                if parsed is not None:
                    parsed_logs.append(parsed)

        # Isolate ERROR and CRITICAL logs using filter() and a lambda expression
        critical_or_error_logs = list(
            filter(lambda entry: entry["status"] in ("ERROR", "CRITICAL"), parsed_logs)
        )

        report_content = generate_report(critical_or_error_logs)

        with open(output_path, "w", encoding="utf-8") as outfile:
            outfile.write(report_content)

        print(f"Success! Analysis complete. Report saved to '{output_filename}'.")
        print(f"Total ERROR/CRITICAL events recorded: {len(critical_or_error_logs)}")

    except FileNotFoundError:
        print(
            f"Error: Could not find '{input_filename}'. Please verify the file name "
            "and ensure it is placed in the project directory."
        )
    except PermissionError:
        print(
            f"Error: Permission denied when accessing '{input_filename}' or '{output_filename}'."
        )


if __name__ == "__main__":
    print("Scenario 1: Analyzing existing server_logs.txt")
    analyze_logs("server_logs.txt", "error_report.txt")

    print("\nScenario 2: Testing missing file exception handling")
    analyze_logs("missing_logs.txt", "error_report.txt")
