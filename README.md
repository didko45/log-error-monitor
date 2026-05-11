# Log Error Monitor

A lightweight Python script that scans Tomcat application logs (`catalina.out`, `access.log`) for `ERROR` and `SEVERE` entries and prints them to the terminal with color-highlighted keywords and timestamps.

## Features

- **Recursive log discovery** — searches configured base directories for known log filenames
- **Colorised output** — `ERROR` highlighted in red, `SEVERE` in yellow using ANSI escape codes
- **Timestamp extraction** — pulls `[HH:MM]` markers from each matching line
- **Configurable directories** — pass `--dirs` to override the default search paths at runtime
- **Zero dependencies** — uses only the Python standard library

## Tech Stack

- Python 3.6+
- Standard library only (`os`, `re`, `argparse`)

## Installation

```bash
git clone https://github.com/didko45/log-error-monitor.git
cd log-error-monitor
# No pip install needed
```

## Usage

```bash
# Scan default directories (/var/apphome, /apphome)
python log_monitor.py

# Scan custom directories
python log_monitor.py --dirs /opt/tomcat/logs /srv/app/logs
```

Example output:

```
/var/apphome/app1/logs/catalina.out [14:32]: java.lang.NullPointerException ERROR in com.example.Service
/var/apphome/app2/logs/catalina.out [14:33]: SEVERE: Failed to initialize component
```

## Screenshots

_Coming soon_

## License

MIT
