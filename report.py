import csv
import json
from collections import defaultdict


def count_log_levels(logs):
    summary = defaultdict(lambda: {"service": "", "ERROR": 0, "WARNING": 0})

    for log in logs:
        service = log["service"]
        summary[service]["service"] = service

        if log["level"] in ("ERROR", "WARNING"):
            summary[service][log["level"]] += 1

    return list(summary.values())


def analyse_costs(billing):
    summary = []

    for row in billing:
        cost = float(row["cost"])
        budget = float(row["budget"])

        summary.append({
            "team": row["team"],
            "cost": round(cost, 2),
            "budget": round(budget, 2),
            "over_budget": "Yes" if cost > budget else "No"
        })

    return summary


def save_json_report(log_summary, cost_summary, malformed):
    report = {
        "log_summary": log_summary,
        "cost_summary": cost_summary,
        "malformed_lines": malformed
    }

    with open("report.json", "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)


def save_csv_report(log_summary, cost_summary):
    with open("report.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Service", "ERROR", "WARNING"])
        for row in log_summary:
            writer.writerow([
                row["service"],
                row["ERROR"],
                row["WARNING"]
            ])

        writer.writerow([])
        writer.writerow(["Team", "Cost", "Budget", "Over Budget"])

        for row in cost_summary:
            writer.writerow([
                row["team"],
                row["cost"],
                row["budget"],
                row["over_budget"]
            ])