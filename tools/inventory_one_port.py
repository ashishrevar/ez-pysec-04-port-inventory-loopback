"""Loopback-guarded single-port & --self-test multi-port inventory checker.
Reinforces catching ConnectionRefusedError vs socket.timeout (both subclasses of OSError).
Usage:
  python inventory_one_port.py --self-test
  python inventory_one_port.py 127.0.0.1 8765
"""
import socket, sys, threading

HOST = "127.0.0.1"


def probe_port(host: str, port: int, timeout: float = 0.3) -> dict:
    if host != "127.0.0.1":
        raise SystemExit("Refusing non-loopback host")
    if not 1 <= port <= 65535:
        raise SystemExit("Invalid port")
    s = socket.socket()
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        return {"host": host, "port": port, "state": "open"}
    except ConnectionRefusedError:
        return {"host": host, "port": port, "state": "closed"}
    except (socket.timeout, TimeoutError, OSError):
        return {"host": host, "port": port, "state": "closed-or-filtered"}
    finally:
        s.close()


def self_test():
    # Open 2 ephemeral loopback ports cleanly, leave 1 closed, and probe all 3!
    listeners = []
    open_ports = []
    for _ in range(2):
        srv = socket.socket()
        srv.bind((HOST, 0))
        srv.listen(1)
        listeners.append(srv)
        open_ports.append(srv.getsockname()[1])

    closed_sock = socket.socket()
    closed_sock.bind((HOST, 0))
    closed_port = closed_sock.getsockname()[1]
    closed_sock.close()

    def accept_loop(srv):
        try:
            c, _ = srv.accept()
            c.close()
        except OSError:
            pass

    for srv in listeners:
        threading.Thread(target=accept_loop, args=(srv,), daemon=True).start()

    results = [probe_port(HOST, p, timeout=2.5) for p in [*open_ports, closed_port]]
    for srv in listeners:
        srv.close()
    print("Self-test explicit allowlist results:")
    for r in results:
        print(" ", r)
    assert [r["state"] for r in results] == ["open", "open", "closed"]
    print("PASS: caught ConnectionRefusedError -> 'closed' on unused port without crashing!")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
    elif len(sys.argv) == 3:
        print(probe_port(sys.argv[1], int(sys.argv[2])))
    else:
        print("Pass `--self-test` or `127.0.0.1 <port>`.")
