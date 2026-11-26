# Sports Management System

A lightweight command-line Python application for managing player records stored locally in a CSV file.

## Features
- **Add Players:** Appends new records after checking for duplicate player IDs.
- **Search & View Players:** Reads and displays player records from CSV storage.
- **Update & Delete Players:** Modifies or removes records and safely rewrites the CSV file using `utf-8-sig` encoding and `newline=''`.

## Requirements
- Python 3.8+ (uses Python's built-in `csv` module; no external dependencies required)

## How to Run
```bash
git clone https://github.com/Ade-a3/SportsManagementSystem.git
cd SportsManagementSystem
python main.py
