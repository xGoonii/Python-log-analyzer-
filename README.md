# Python Login Failure Log Analyzer

A small Python command-line tool that scans a text log, counts failed login events, and groups the failures by IP address.

## Features

- Counts lines scanned and `LOGIN_FAILED` events.
- Counts failed events that have no IP address or an empty `ip=` field.
- Groups failures by IP and sorts the results from most to fewest.
- Reports a helpful error when a file is missing, unreadable, or not UTF-8 text.
- Uses only the Python standard library; no packages to install.

## Run it

You need Python 3.10 or newer. From the repository's root folder, run:

~~~bash
python log_analyzer.py samples/sample.log
~~~

Try the larger sample too:

~~~bash
python log_analyzer.py samples/sample150.log
~~~

## Example

Running the analyzer on `samples/sample.log` prints:

~~~text
Log Analysis Report
-------------------
File: sample.log
Lines scanned: 11
Failed login attempts: 7
Failed attempts with IP: 6
Failed attempts without IP: 1

Failed attempts by IP (highest first):
  192.0.2.20: 6
~~~

## Log format

The analyzer looks for a whitespace-separated `LOGIN_FAILED` field and an optional `ip=` field. The fields can appear in any order.

~~~text
09:01 LOGIN_FAILED user=sam ip=192.0.2.20
09:02 LOGIN_FAILED ip=192.0.2.20 user=sam
09:03 LOGIN_FAILED user=riley
09:04 LOGIN_FAILED user=taylor ip=
~~~

The sample logs are synthetic and use documentation-only IP addresses.

## Project files

~~~text
log_analyzer.py       Main program
samples/              Example input logs
.gitignore            Keeps Python cache files out of Git
~~~

## What I practiced

Python file handling, parsing text records, counting and sorting results, command-line arguments, and handling common file errors.

## Current limits

This is a learning project for a simple log format. It does not validate whether an IP address is real or determine whether an event is malicious.
