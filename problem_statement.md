# Business Problem Statement

Manual inspection of large server logs delays incident triage, can miss ERROR/CRITICAL events, and may crash when files are missing or inaccessible. This project parses structured text logs, isolates high-severity incidents, calculates timestamp bounds and severity counts, and writes a fault-tolerant audit report.

Operational goals: safe path checks, UTF-8 file I/O, graceful exception handling, accurate severity normalization, and readable reporting.
