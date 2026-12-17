# Name: Palak Kumari
# ERP ID : RU-25-10940
# Unit: 4
# Question Number: 4.1

from datetime import datetime
from collections import Counter
import re

log_lines = [
    "2026-12-17 09:00:01 INFO Server started successfully",
    "2026-12-17 09:01:12 INFO User login completed",
    "2026-12-17 09:02:15 WARNING Disk space is getting low",
    "2026-12-17 09:03:20 ERROR Database connection failed",
    "2026-12-17 09:04:10 INFO Request received from client",
    "2026-12-17 09:05:11 INFO Request processed successfully",
    "2026-12-17 09:06:12 WARNING Slow network response detected",
    "2026-12-17 09:07:13 INFO User logout completed",
    "2026-12-17 09:08:14 ERROR File not found on server",
    "2026-12-17 09:09:15 INFO Backup process started",
    "2026-12-17 09:10:16 INFO Backup process completed",
    "2026-12-17 09:11:17 WARNING Memory usage is high",
    "2026-12-17 09:12:18 INFO New user account created",
    "2026-12-17 09:13:19 ERROR Invalid request received",
    "2026-12-17 09:14:20 INFO Server health check passed",
    "2026-12-17 09:15:21 INFO Request received from client",
    "2026-12-17 09:16:22 WARNING Disk space is low",
    "2026-12-17 09:17:23 INFO Session saved successfully",
    "2026-12-17 09:18:24 ERROR Database timeout occurred",
    "2026-12-17 09:19:25 INFO Server running normally"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[A-Za-z]+\b", content.lower())
severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}

for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1

report = []
report.append("SERVER LOG ANALYSIS REPORT")
report.append("=" * 35)
report.append(f"Total lines: {len(lines)}")
report.append(f"Total words: {len(words)}")
report.append(f"Total characters: {len(content)}")
report.append("\nSeverity counts:")
for level, count in severity.items():
    report.append(f"{level}: {count}")
report.append("\nTop 5 frequent words:")
for word, count in Counter(words).most_common(5):
    report.append(f"{word}: {count}")

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write("Analysis executed at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("\n".join(report))
print("\nFiles created: server.log, report.txt, audit.txt")
