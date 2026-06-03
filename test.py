from data.database import fetch_reports

reports = fetch_reports()

for report in reports:
    print(report)
