# Name: Komal Singh
# ERP ID: RU-25-10692
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from pathlib import Path
from collections import Counter
from datetime import datetime

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

# Create a sample server log containing 20 entries.
sample_logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:01:00 INFO User login successful",
    "2026-12-19 09:02:00 WARNING Disk space is getting low",
    "2026-12-19 09:03:00 INFO Request received from client",
    "2026-12-19 09:04:00 ERROR Database connection failed",
    "2026-12-19 09:05:00 INFO Retrying database connection",
    "2026-12-19 09:06:00 INFO Database connection restored",
    "2026-12-19 09:07:00 WARNING High memory usage detected",
    "2026-12-19 09:08:00 INFO User logout successful",
    "2026-12-19 09:09:00 ERROR File not found",
    "2026-12-19 09:10:00 INFO Backup started",
    "2026-12-19 09:11:00 INFO Backup completed",
    "2026-12-19 09:12:00 WARNING Slow response from service",
    "2026-12-19 09:13:00 INFO New request received",
    "2026-12-19 09:14:00 ERROR Permission denied",
    "2026-12-19 09:15:00 INFO Cache cleared",
    "2026-12-19 09:16:00 INFO Server health check passed",
    "2026-12-19 09:17:00 WARNING CPU usage is high",
    "2026-12-19 09:18:00 INFO User login successful",
    "2026-12-19 09:19:00 ERROR Network timeout"
]

with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []

for line in lines:
    parts = line.split()
    if len(parts) >= 3 and parts[2] in severity_count:
        severity_count[parts[2]] += 1
    all_words.extend(word.strip(".,:!?").lower() for word in parts[3:])

word_count = len(all_words)
character_count = sum(len(line.rstrip("\n")) for line in lines)
top_words = Counter(all_words).most_common(5)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "==========================",
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total message words: {word_count}",
    f"Total characters (excluding newline): {character_count}",
    "",
    "Severity counts:"
]
for level, count in severity_count.items():
    report.append(f"{level}: {count}")

report.extend(["", "Top 5 most frequent message words:"])
for word, count in top_words:
    report.append(f"{word}: {count}")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open(audit_file, "a", encoding="utf-8") as file:
    file.write("Analysis executed at: " + datetime.now().isoformat(timespec="seconds") + "\n")

print("\n".join(report))
print("\nFiles created: server.log, report.txt, audit.txt")
