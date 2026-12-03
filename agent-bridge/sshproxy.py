#!/usr/bin/env python3
"""ProxyCommand helper: tunnel SSH through the egress HTTP proxy via CONNECT.
Reads proxy URL (with creds) from HTTPS_PROXY/https_proxy env. Usage: sshproxy.py <host> <port>
"""
import base64
import os
import socket
import sys
import threading
from urllib.parse import urlparse


def main():
    host, port = sys.argv[1], int(sys.argv[2])
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
    u = urlparse(proxy)
    if not u.hostname:
        sys.stderr.write("no proxy in env\n")
        sys.exit(1)
    s = socket.create_connection((u.hostname, u.port or 3128), timeout=20)
    auth = ""
    if u.username:
        creds = f"{u.username}:{u.password or ''}"
        auth = "Proxy-Authorization: Basic " + base64.b64encode(creds.encode()).decode() + "\r\n"
    req = (f"CONNECT {host}:{port} HTTP/1.1\r\n"
           f"Host: {host}:{port}\r\n"
           f"{auth}\r\n")
    s.sendall(req.encode())
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = s.recv(4096)
        if not chunk:
            sys.stderr.write("proxy closed during CONNECT\n")
            sys.exit(1)
        data += chunk
    status = data.split(b"\r\n", 1)[0]
    if b" 200" not in status:
        sys.stderr.write(f"proxy refused: {status!r}\n")
        sys.exit(1)

    def fwd_sock_to_fd(src_sock, dst_fd):
        try:
            while True:
                d = src_sock.recv(65536)
                if not d:
                    break
                os.write(dst_fd, d)
        except OSError:
            pass

    def fwd_fd_to_sock(src_fd, dst_sock):
        try:
            while True:
                d = os.read(src_fd, 65536)
                if not d:
                    break
                dst_sock.sendall(d)
        except OSError:
            pass

    t = threading.Thread(target=fwd_sock_to_fd, args=(s, 1), daemon=True)
    t.start()
    fwd_fd_to_sock(0, s)


if __name__ == "__main__":
    main()
