#!/usr/bin/env python3
"""
log_monitor.py — Tail application logs and highlight ERROR / SEVERE lines.

Works with Tomcat (catalina.out) and standard access logs.
Searches BASE_DIRS recursively for known log filenames.
"""

import os
import time
import re
import argparse

# ANSI colors
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# Directories to search — adjust to match your environment
BASE_DIRS = ["/var/apphome", "/apphome"]
LOG_FILES = ["catalina.out", "access.log"]
KEYWORDS = ["ERROR", "SEVERE"]


def colorize(line):
    """Highlight keywords in color."""
    return (
        line.replace("ERROR", f"{RED}ERROR{RESET}")
            .replace("SEVERE", f"{YELLOW}SEVERE{RESET}")
    )


def extract_timestamp(line):
    """Extract [HH:MM] from log line."""
    match = re.search(r"\[\d{1,2}:\d{2}\]", line)
    return match.group(0) if match else "(NO_TIME)"


def find_active_logs():
    """Search for active log files in all base dirs."""
    found = []
    for base_dir in BASE_DIRS:
        if not os.path.exists(base_dir):
            continue
        for root, dirs, files in os.walk(base_dir):
            for name in files:
                if name in LOG_FILES:
                    found.append(os.path.join(root, name))
    return found


def print_errors(path):
    """Print matching lines from a given log file."""
    try:
        with open(path, "r", errors="ignore") as f:
            for line in f:
                if any(k in line for k in KEYWORDS):
                    timestamp = extract_timestamp(line)
                    print(f"{path} {timestamp}: {colorize(line.strip())}")
    except Exception as e:
        print(f"[!] Failed to read {path}: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Scan application logs for ERROR and SEVERE entries."
    )
    parser.add_argument(
        "--dirs",
        nargs="+",
        default=BASE_DIRS,
        help="Directories to search (default: %(default)s)",
    )
    args = parser.parse_args()

    log_files = find_active_logs()

    if not log_files:
        print("[!] No active log files found.")
        return

    for log in log_files:
        print_errors(log)


if __name__ == "__main__":
    main()
