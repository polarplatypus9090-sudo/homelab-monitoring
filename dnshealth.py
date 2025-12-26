import time
import subprocess
from datetime import datetime

DOMAINS = ["google.com", "cloudflare.com", "github.com"]
LOGFILE = "/var/log/dns_health.log"

def check_dns(domain):
    try:
        subprocess.check_output(
            ["dig", "+time=2", "+tries=1", domain],
            stderr=subprocess.DEVNULL
        )
        return True
    except subprocess.CalledProcessError:
        return False

with open(LOGFILE, "a") as log:
    timestamp = datetime.now().isoformat()
    for domain in DOMAINS:
        status = "OK" if check_dns(domain) else "FAIL"
        log.write(f"{timestamp} {domain} {status}\n")
