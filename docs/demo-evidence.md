# Offline demo evidence

Verified locally on 29 November 2026 using Python 3.14.2 and pytest 9.2.0, commit e60507d. The terminal output supplied by the project operator showed six expected health classifications, a 733-byte CSV, persistent log entries, 28 passing tests and 96.05% coverage.

## Reproduce

```powershell
python -m src.main --demo
$report = Get-ChildItem .\reports\*.csv | Sort-Object LastWriteTime -Descending | Select-Object -First 1
Import-Csv $report.FullName | Format-Table instance_id,name,state,cpu_utilization,health -AutoSize
Get-Content .\logs\monitoring.log -Tail 20
```

## Evidence files

- [CSV summary](examples/demo-summary.csv): transcribed from the verified terminal table, not the original full CSV.
- [Log excerpt](examples/demo-monitoring.log.txt): transcribed from the verified terminal output.
- [CI run](https://github.com/Chaitanya5068/CloudWatch-Buddy/actions/runs/46185116880): successful demo implementation validation.

## Screenshot checklist

Actual screenshots were not supplied. Capture the VS Code demo terminal, CSV opened in Excel, persistent log output, pytest coverage summary and successful GitHub Actions run. Save sanitized images in docs/screenshots/ and link them here. Do not include credentials or account identifiers. Live AWS validation is now documented separately in [live validation evidence](live-validation.md).
