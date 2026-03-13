import csv
import os

def init_log(file_path):
    """Initializes the CSV error log file if it doesn't exist."""
    if not os.path.exists(file_path):
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['URL', 'Error'])

def log_error(file_path, url, error_msg):
    """Appends an error log entry to the CSV file."""
    init_log(file_path)
    with open(file_path, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([url, str(error_msg)])
