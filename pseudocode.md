# Pseudocode

```text
FUNCTION ParseLogLine(line)
  cleaned <- TRIM(line)
  IF cleaned is empty: RETURN NULL
  parts <- SPLIT(cleaned, " ", max_splits=3)
  IF LENGTH(parts) < 4: RETURN NULL
  RETURN {date: parts[0], time: parts[1], timestamp: parts[0]+" "+parts[1],
          status: UPPERCASE(parts[2]), message: parts[3]}

FUNCTION FilterCriticalLogs(records)
  RETURN LIST(FILTER(LAMBDA e: e.status IN ["ERROR", "CRITICAL"], records))

FUNCTION GenerateReport(records)
  total <- LENGTH(records)
  initialize report header and total
  IF total > 0:
    calculate MIN/MAX timestamps and ERROR/CRITICAL counts
    append numbered incident details
  ELSE append no-incidents message
  RETURN JOIN(report, newline)

FUNCTION AnalyzeServerLogs(input, output)
  resolve base, input and output paths
  IF input does not exist: print notice; RETURN false
  TRY read and parse each line; filter; generate; write report; RETURN true
  CATCH FileNotFoundError, PermissionError, OSError: print diagnostic; RETURN false
```
