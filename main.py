import sys
from parsers import read_log, read_billing
from report import (
    count_log_levels,
    analyse_costs,
    save_json_report,
    save_csv_report
)
from tabulate import tabulate


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_file = sys.argv[1]
    billing_file = sys.argv[2]

    try:
        logs, malformed = read_log(log_file)
        billing = read_billing(billing_file)
    except FileNotFoundError as error:
        print(f"Error: {error}")
        sys.exit(1)

    log_summary = count_log_levels(logs)
    cost_summary = analyse_costs(billing)

    print("\nLOG SUMMARY")
    print(tabulate(
        log_summary,
        headers="keys",
        tablefmt="grid"
    ))

    print("\nBILLING SUMMARY")
    print(tabulate(
        cost_summary,
        headers="keys",
        tablefmt="grid"
    ))

    print(f"\nMalformed log lines skipped: {malformed}")

    save_json_report(log_summary, cost_summary, malformed)
    save_csv_report(log_summary, cost_summary)

    print("Reports saved: report.json and report.csv")


if __name__ == "__main__":
    main()