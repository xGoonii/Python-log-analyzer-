"""Summarize failed login attempts from a whitespace-delimited log file."""

import argparse
import sys
from collections import Counter
from pathlib import Path


def extract_ip(line: str) -> str | None:
    """Return the value of an ip= field, or None when it is missing or empty."""
    for field in line.split():
        if field.startswith("ip="):
            ip_address = field.partition("=")[2]
            return ip_address or None
    return None


def analyze_log(log_path: Path) -> tuple[int, int, int, Counter[str]]:
    """Count lines, failed logins, missing IPs, and failures by IP address."""
    lines_scanned = 0
    failed_logins = 0
    failures_without_ip = 0
    failures_by_ip: Counter[str] = Counter()

    with log_path.open("r", encoding="utf-8") as log_file:
        for line in log_file:
            lines_scanned += 1

            # Match the event field exactly so similar text is not counted by mistake.
            if "LOGIN_FAILED" not in line.split():
                continue

            failed_logins += 1
            ip_address = extract_ip(line)

            if ip_address is None:
                failures_without_ip += 1
            else:
                failures_by_ip[ip_address] += 1

    return lines_scanned, failed_logins, failures_without_ip, failures_by_ip


def print_report(
    log_path: Path,
    lines_scanned: int,
    failed_logins: int,
    failures_without_ip: int,
    failures_by_ip: Counter[str],
) -> None:
    """Print a readable summary of the analyzed log."""
    failures_with_ip = sum(failures_by_ip.values())

    print("Log Analysis Report")
    print("-------------------")
    print(f"File: {log_path.name}")
    print(f"Lines scanned: {lines_scanned}")
    print(f"Failed login attempts: {failed_logins}")
    print(f"Failed attempts with IP: {failures_with_ip}")
    print(f"Failed attempts without IP: {failures_without_ip}")
    print()

    if not failures_by_ip:
        print("No failed login attempts with an IP address were found.")
        return

    print("Failed attempts by IP (highest first):")
    sorted_failures = sorted(
        failures_by_ip.items(),
        key=lambda item: (-item[1], item[0]),
    )
    for ip_address, count in sorted_failures:
        print(f"  {ip_address}: {count}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Count failed logins in a text log and group them by IP address."
    )
    parser.add_argument("log_file", type=Path, help="Path to the log file to analyze")
    args = parser.parse_args()

    if not args.log_file.is_file():
        print(f"Error: log file not found: {args.log_file}", file=sys.stderr)
        return 1

    try:
        report = analyze_log(args.log_file)
    except PermissionError:
        print(f"Error: permission denied while reading {args.log_file}", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"Error: {args.log_file} is not a readable UTF-8 text file", file=sys.stderr)
        return 1

    print_report(args.log_file, *report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
