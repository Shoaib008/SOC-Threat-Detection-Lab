from log_analysis.log_analyzer import analyze_logs
from phishing.phishing_detector import check_phishing
from datetime import datetime

def save_report(alerts):
    with open("reports/output_report.txt", "a") as f:
        for alert in alerts:
            f.write(f"{datetime.now()} - {alert}\n")

def run_soc_tool():
    print("=== SOC TOOL STARTED ===")

    all_alerts = []

    # Log Analysis
    print("\n[1] Running Log Analysis...")
    log_alerts = analyze_logs("logs/sample_logs.txt")
    all_alerts.extend(log_alerts)

    # Phishing Detection
    print("\n[2] Running Phishing Detection...")
    url = input("Enter URL to scan: ")
    phishing_alerts = check_phishing(url)
    all_alerts.extend(phishing_alerts)

    # ✅ CLEAN OUTPUT (THIS IS STEP 2)
    print("\n===== ALERTS =====")
    for alert in all_alerts:
        print(alert)

    # Save report
    save_report(all_alerts)
    print("\n[✔] Report saved in reports/output_report.txt")

if __name__ == "__main__":
    run_soc_tool()