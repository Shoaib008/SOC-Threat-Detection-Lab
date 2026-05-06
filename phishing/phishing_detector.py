def check_phishing(url):
    alerts = []

    if "login" in url or "bank" in url:
        alerts.append(f"[HIGH] Phishing risk detected in URL: {url}")
    elif len(url) > 50:
        alerts.append(f"[MEDIUM] Suspicious long URL: {url}")
    else:
        alerts.append(f"[LOW] URL seems safe: {url}")

    return alerts