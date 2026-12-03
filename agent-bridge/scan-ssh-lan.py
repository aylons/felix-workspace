import socket, sys
from concurrent.futures import ThreadPoolExecutor

subnets = ["192.168.0.", "192.168.68."]
ports = [22, 5900, 7000, 5000]

def check(args):
    ip, port = args
    try:
        s = socket.create_connection((ip, port), timeout=1.2)
        banner = b""
        if port == 22:
            s.settimeout(1.5)
            try:
                banner = s.recv(100)
            except OSError:
                pass
        s.close()
        return (ip, port, banner.decode(errors="replace").strip())
    except OSError:
        return None

targets = [(f"{sn}{i}", p) for sn in subnets for i in range(1, 255) for p in ports]
found = []
with ThreadPoolExecutor(max_workers=120) as ex:
    for r in ex.map(check, targets):
        if r:
            found.append(r)
            print("OPEN", r[0], r[1], r[2], flush=True)
print("DONE", len(found))
