def analyze_logs(file):
    failed_logins = {}

    with open(file, 'r') as f:
        for line in f:
            if "FAILED LOGIN" in line:
                ip = line.split("IP:")[1].strip()

                if ip in failed_logins:
                    failed_logins[ip] += 1
                else:
                    failed_logins[ip] = 1

    alerts = []   # ✅ THIS LINE WAS MISSING

    for ip, count in failed_logins.items():
        if count > 3:
            alert = f"[HIGH] Brute Force Attack detected from IP: {ip}"
            alerts.append(alert)

    return alerts