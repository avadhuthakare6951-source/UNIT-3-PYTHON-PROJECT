# Analyzer Flowcharts

## Log parsing and filtering (`analyze_server_logs`)
```text
[START] -> Resolve paths -> Input exists?
  No -> Print notice -> [END]
  Yes -> try: open/read -> parse lines -> filter ERROR/CRITICAL
       -> generate report -> write report -> print success -> [END]
       exceptions -> print diagnostic -> [END]
```

## Report generation (`generate_report`)
```text
[START] -> Count incidents -> Count > 0?
  No -> Append no-incidents message
  Yes -> timestamps -> min/max -> severity counts -> append incident details
  -> Join report lines -> [END]
```
