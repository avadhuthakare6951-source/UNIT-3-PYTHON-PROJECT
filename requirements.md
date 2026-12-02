# Software Requirements Specification

## Functional
- Resolve paths relative to the script with `os.path`.
- Parse non-empty lines into date, time, timestamp, status and message; reject malformed lines.
- Normalize severity with `.upper()` and retain ERROR/CRITICAL using `filter()` and `lambda`.
- Report total, severity counts, earliest/latest timestamps, and incident details.
- Write UTF-8 report using `with open(..., 'w')`.
- Handle `FileNotFoundError`, `PermissionError`, and `OSError` gracefully.

## Non-functional
- Fault tolerant, accurate, stream-oriented O(n) processing, modular and maintainable.
