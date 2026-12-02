# Test Cases (12)

| # | Test | Expected result |
|---|---|---|
|1|Analyze standard sample|9 lines; 4 incidents (2 ERROR, 2 CRITICAL); report saved|
|2|Missing input file|Notice and graceful failure, no crash|
|3|Valid log line|All fields parsed|
|4|Message containing spaces|Full message retained|
|5|Blank line|Returns None|
|6|Malformed short line|Returns None|
|7|Lowercase severity|Normalized and filtered as ERROR|
|8|INFO/WARNING entries|Excluded from incident report|
|9|Timestamp bounds|Earliest 08:12:03; latest 09:02:51 on 2026-11-30|
|10|No incidents|Zero count; no min/max error|
|11|Output persistence|UTF-8 formatted report saved|
|12|Concept demo|Runs five demonstrations and cleans temporary file|

## Debugging notes
- Use `split(" ", 3)` to preserve multi-word messages.
- Guard min/max with a non-empty incident check.
- Resolve paths from `__file__`, not the terminal's working directory.
