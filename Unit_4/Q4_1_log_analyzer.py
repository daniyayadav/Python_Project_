# Name: Daniya Yadav
# Roll Number: RU-25-10441

from collections import Counter
from datetime import datetime
import re

sample_lines = [
    "2026-12-01 09:00:01 INFO Server started successfully",
    "2026-12-01 09:01:12 INFO User login completed",
    "2026-12-01 09:02:20 WARNING CPU usage is high",
    "2026-12-01 09:03:31 ERROR Database connection failed",
    "2026-12-01 09:04:45 INFO Request processed",
    "2026-12-01 09:05:10 INFO Cache refreshed",
    "2026-12-01 09:06:22 WARNING Memory usage is high",
    "2026-12-01 09:07:30 INFO User logout completed",
    "2026-12-01 09:08:44 ERROR File not found",
    "2026-12-01 09:09:55 INFO Backup started",
    "2026-12-01 09:10:06 INFO Backup completed",
    "2026-12-01 09:11:17 WARNING Disk space is low",
    "2026-12-01 09:12:28 ERROR Authentication failed",
    "2026-12-01 09:13:39 INFO Request processed",
    "2026-12-01 09:14:40 INFO Server health check passed",
    "2026-12-01 09:15:51 WARNING Network latency detected",
    "2026-12-01 09:16:02 INFO User login completed",
    "2026-12-01 09:17:13 ERROR Service unavailable",
    "2026-12-01 09:18:24 INFO Cache refreshed",
    "2026-12-01 09:19:35 INFO Server running normally"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\\n".join(sample_lines) + "\\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {level: 0 for level in ("INFO", "WARNING", "ERROR")}
words = Counter()
for line in lines:
    match = re.search(r"\\b(INFO|WARNING|ERROR)\\b", line)
    if match:
        severity[match.group(1)] += 1
    words.update(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 30,
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    "Severity counts:"
]
report.extend(f"  {key}: {value}" for key, value in severity.items())
report.append("Top 5 frequent words:")
report.extend(f"  {word}: {count}" for word, count in words.most_common(5))

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\\n".join(report))
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\\n")

print("\\n".join(report))
print("Created server.log, report.txt and updated audit.txt.")
