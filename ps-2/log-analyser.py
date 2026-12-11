import sys
from collections import Counter

if len(sys.argv) != 2:
    print("Usage: python3 log_analyzer.py <log_file>")
    sys.exit(1)

log_file = sys.argv[1]

try:
    with open(log_file, "r") as file:
        logs = file.readlines()

except FileNotFoundError:
    print("Error: Log file not found.")
    sys.exit(1)

ip_list = []
page_list = []
error_count = 0
total_requests = 0

for line in logs:
    parts = line.split()

    if len(parts) < 9:
        continue

    ip = parts[0]
    page = parts[6]
    status = parts[8]

    total_requests += 1
    ip_list.append(ip)
    page_list.append(page)

    if status == "404":
        error_count += 1

print("\n========== LOG FILE REPORT ==========")

print("Total Requests:", total_requests)
print("404 Errors:", error_count)

print("\nMost Requested Pages:")
for page, count in Counter(page_list).most_common(5):
    print(page, "-", count, "requests")

print("\nTop 5 IP Addresses:")
for ip, count in Counter(ip_list).most_common(5):
    print(ip, "-", count, "requests")

print("\nLog analysis completed.")

