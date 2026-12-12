import csv


def read_log(filename):
    logs = []
    malformed = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(" ", 4)

            if len(parts) != 5:
                malformed += 1
                continue

            timestamp, service, level, separator, message = parts

            if level not in ("ERROR", "WARNING", "INFO"):
                malformed += 1
                continue

            logs.append({
                "timestamp": timestamp,
                "service": service,
                "level": level,
                "message": message
            })

    return logs, malformed


def read_billing(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))