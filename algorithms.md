# Algorithms

## Parse a log line
1. Strip whitespace; return None if empty.
2. Split at most three times on spaces.
3. If fewer than four fields, return None.
4. Return date, time, combined timestamp, uppercase status, and remaining message.

## Filter incidents
Apply `filter(lambda entry: entry['status'] in ('ERROR', 'CRITICAL'), parsed_logs)` and convert to a list.

## Generate report
Count entries; if nonzero, calculate min/max timestamps and severity counts and append numbered incidents. Otherwise state that no incidents were found. Join lines with newline.

## Analyze file
Resolve paths; verify input exists; read and parse line-by-line; filter; generate report; write output; catch file-related exceptions and return success/failure.
