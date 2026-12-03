#!/usr/bin/env python3
"""ProxyCommand helper: tunnel TCP (e.g. SSH) to a tailnet address through
the runtime HTTP proxy with its port changed to 3130 (see
~/docs/devices/tailscale.md). The proxy URL (with credentials) is read from
the HTTPS_PROXY environment variable at runtime and never printed or stored.

Usage: tsconnect.py <host> <port>   (ssh substitutes %h %p)
"""
import base64
import os
import socket
import sys
import threading
from urllib.parse import urlparse, unquote


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: tsconnect.py <host> <port>", file=sys.stderr)
        return 2
    target_host, target_port = sys.argv[1], int(sys.argv[2])

    raw = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if not raw:
        print("HTTPS_PROXY not set", file=sys.stderr)
        return 1
    # Same transform as the doc: strip the existing port, use 3130 instead.
    base = raw.rsplit(":", 1)[0] + ":3130"
    proxy = urlparse(base)
    proxy_host = proxy.hostname
    proxy_port = proxy.port or 3130

    sock = socket.create_connection((proxy_host, proxy_port), timeout=30)

    lines = [
        f"CONNECT {target_host}:{target_port} HTTP/1.1",
        f"Host: {target_host}:{target_port}",
    ]
    if proxy.username:
        user = unquote(proxy.username)
        pw = unquote(proxy.password or "")
        token = base64.b64encode(f"{user}:{pw}".encode()).decode()
        lines.append(f"Proxy-Authorization: Basic {token}")
    lines += ["", ""]
    sock.sendall("\r\n".join(lines).encode())

    # Read the proxy response headers.
    buf = b""
    while b"\r\n\r\n" not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            print("proxy closed connection during CONNECT", file=sys.stderr)
            return 1
        buf += chunk
    status_line = buf.split(b"\r\n", 1)[0].decode("latin-1")
    parts = status_line.split(" ", 2)
    if len(parts) < 2 or parts[1] != "200":
        print(f"CONNECT failed: {status_line}", file=sys.stderr)
        return 1
    leftover = buf.split(b"\r\n\r\n", 1)[1]
    if leftover:
        sys.stdout.buffer.write(leftover)
        sys.stdout.buffer.flush()

    def stdin_to_sock() -> None:
        try:
            while True:
                data = sys.stdin.buffer.read1(65536) if hasattr(sys.stdin.buffer, "read1") else sys.stdin.buffer.read(65536)
                if not data:
                    break
                sock.sendall(data)
        except OSError:
            pass
        finally:
            try:
                sock.shutdown(socket.SHUT_WR)
            except OSError:
                pass

    t = threading.Thread(target=stdin_to_sock, daemon=True)
    t.start()
    try:
        while True:
            data = sock.recv(65536)
            if not data:
                break
            sys.stdout.buffer.write(data)
            sys.stdout.buffer.flush()
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
