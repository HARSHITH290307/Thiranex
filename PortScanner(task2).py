import socket
host = input("Enter IP Address: ")
ports = [21,22,23,25,53,80,110,143,443,445,3389]
print("Scanning...")
for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host, port))
    if result == 0:
        print(f"Port {port} is OPEN")
    else:
        print(f"Port {port} is CLOSED")
    s.close()