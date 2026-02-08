# OpenCode Cybersecurity Induction Tasks

This repository contains my submission for the OpenCode Club Cybersecurity Induction. It includes practical scripts for network monitoring and security simulations, along with theoretical writeups and traffic analysis evidence.

## 📂 Repository Structure

```text
OpenCode/
│
├── watchdog/           # Task 1: Network Connectivity & Logging
│   ├── watchdog.py            # The main Python automation script
│   ├── watchdog_log.txt       # Generated logs (Ping & DNS results)
│   ├── traffic.pcap           # Wireshark capture of the script's activity
│   └── writeup.txt            # Theory answers (OSI Model, Protocols)
│
└── dos/         # Task 2: SYN Flood Simulation (Bonus)
    ├── syn_flood.py           # Scapy script to simulate DoS attack
    ├── attack_log.pcap        # Wireshark capture of the attack (Loopback)
    └── defense.txt            # Theory answers (SYN Cookies, Half-Open Connections)
