# Name: Abhishek Kumar
# ERP/Roll Number: RU-25-10051
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login successful",
    "2026-12-01 09:10:00 WARNING Disk space is getting low",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO User logout successful",
    "2026-12-01 09:25:00 INFO Server checked health",
    "2026-12-01 09:30:00 WARNING High memory usage detected",
    "2026-12-01 09:35:00 INFO Backup started",
    "2026-12-01 09:40:00 INFO Backup completed",
    "2026-12-01 09:45:00 ERROR File not found",
    "2026-12-01 09:50:00 INFO Request received",
    "2026-12-01 09:55:00 INFO Request processed",
    "2026-12-01 10:00:00 WARNING Slow response detected",
    "2026-12-01 10:05:00 INFO Cache refreshed",
    "2026-12-01 10:10:00 ERROR Service unavailable",
    "2026-12-01 10:15:00 INFO Service restarted",
    "2026-12-01 10:20:00 INFO User login successful",
    "2026-12-01 10:25:00 WARNING Retry limit reached",
    "2026-12-01 10:30:00 INFO Server running normally",
    "2026-12-01 10:35:00 INFO Task completed"
]

# Write mode creates the sample log file.
with open("server.log", "w") as log_file:
    log_file.write("\n".join(sample_logs) + "\n")

# Read mode reads and analyzes the log.
with open("server.log", "r") as log_file:
    lines = log_file.readlines()

severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []

for line in lines:
    parts = line.split()
    if len(parts) >= 4 and parts[2] in severity_count:
        severity_count[parts[2]] += 1
    message = " ".join(parts[3:])
    all_words.extend(re.findall(r"[A-Za-z]+", message.lower()))

word_count = Counter(all_words)
top_five_words = word_count.most_common(5)
total_characters = sum(len(line) for line in lines)

report_lines = [
    "========== SERVER LOG ANALYSIS REPORT ==========",
    "Total lines: " + str(len(lines)),
    "Total words: " + str(len(all_words)),
    "Total characters: " + str(total_characters),
    "INFO count: " + str(severity_count["INFO"]),
    "WARNING count: " + str(severity_count["WARNING"]),
    "ERROR count: " + str(severity_count["ERROR"]),
    "Top 5 frequent words: " + str(top_five_words)
]

# Write mode creates the report.
with open("report.txt", "w") as report_file:
    report_file.write("\n".join(report_lines))

# Append mode adds each execution time to audit.txt.
with open("audit.txt", "a") as audit_file:
    audit_file.write("Execution time: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report_lines))
print("Created server.log, report.txt and audit.txt.")
