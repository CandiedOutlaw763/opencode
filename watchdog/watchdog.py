import datetime
import os
import subprocess
import socket

content = []

current = datetime.datetime.now()
print("[*] Network Watchdog Initiated...", current)
content.append(f"[*] Network Watchdog Initiated... {current}\n")

print("[*] Pinging google.com 5 times...")
param = "-n" if os.name == "nt" else "-c"
command = ["ping", param, "5", "google.com"]
result = subprocess.run(command, capture_output = True, text = True)
print(result.stdout)
content.append(f"\n--- PING OUTPUT ---\n{result.stdout}\n")

ip_address = socket.gethostbyname("nitrkl.ac.in")
dns_msg = f"Resolved IP for nitrkl.ac.in: {ip_address}"
print(dns_msg)
content.append(f"\n--- DNS RESOLUTION ---\n{dns_msg}\n")

with open("watchdog_log.txt", "w") as f:
    f.writelines(content)
print("[*] Logs saved to watchdog_log.txt")