"""Loopback test server: listens on 127.0.0.1 only, answers one connection, then exits.
Usage: python serve_one.py 8765
"""
import socket, sys

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
with socket.socket() as server:
    server.bind(("127.0.0.1", port))
    server.listen(1)
    server.settimeout(120)
    print(f"listening on 127.0.0.1:{port} for one connection")
    conn, _ = server.accept()
    conn.close()
