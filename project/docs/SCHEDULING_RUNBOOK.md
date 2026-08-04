# Scheduling Runbook

## Linux or macOS
Use an explicit project directory and uv:

```bash
cd /opt/business-automation
uv run business-automation process /data/incoming/work-items.csv   --output-dir /data/output   --archive-dir /data/archive
```

## Windows Task Scheduler
Configure:

- Program: `uv`
- Arguments: `run business-automation process C:\Automation\incoming\work-items.csv --output-dir C:\Automation\output --archive-dir C:\Automation\archive`
- Start in: the project directory
- Run only one instance
- Capture stdout and stderr
- Use a dedicated least-privilege account

## Monitoring
Alert when:
- the process exits unexpectedly;
- rejected rows exceed the agreed threshold;
- no successful run occurs within the schedule;
- retry count rises;
- output or archive is missing.
