# Name: Satyam Kumar | Roll No: ERP-11307 | Unit: 4 | Question: 4.1
from datetime import datetime
from collections import Counter
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed",
    "2026-12-01 09:25:00 INFO User logout completed",
    "2026-12-01 09:30:00 WARNING Disk space is low",
    "2026-12-01 09:35:00 INFO Backup started",
    "2026-12-01 09:40:00 ERROR File not found",
    "2026-12-01 09:45:00 INFO Backup completed",
    "2026-12-01 09:50:00 INFO Server health check passed",
    "2026-12-01 09:55:00 WARNING Slow response detected",
    "2026-12-01 10:00:00 INFO New request received",
    "2026-12-01 10:05:00 ERROR Service unavailable",
    "2026-12-01 10:10:00 INFO Service restarted",
    "2026-12-01 10:15:00 INFO User login completed",
    "2026-12-01 10:20:00 WARNING CPU usage is high",
    "2026-12-01 10:25:00 INFO Request processed",
    "2026-12-01 10:30:00 INFO Server running normally",
    "2026-12-01 10:35:00 ERROR Network timeout"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[\w'-]+\b", content.lower())
severity = {level: sum(level in line for line in lines)
            for level in ("INFO", "WARNING", "ERROR")}
top_words = Counter(words).most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {len(content)}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    f"Top 5 words: {top_words}"
]
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write("Report generated at " + datetime.now().isoformat() + "\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
