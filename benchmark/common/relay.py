#!/usr/bin/python3
"""Carry connections across the wall. Standard library only.

Inside the wall there is no network: nothing outside can be reached by address.
The only ways out are unix sockets bound in from outside, each a pipe to one
fixed thing.

  relay.py outer SOCKET HOST:PORT               outside: a connection to SOCKET goes to HOST:PORT, and nowhere else
  relay.py inner PORT=SOCKET [...] -- ARGV...   inside: a connection to 127.0.0.1:PORT goes to SOCKET; then ARGV is
                                                run, and its exit code is this program's
"""

from __future__ import annotations

import os
import signal
import socket
import subprocess
import sys
import threading


def _pump(source: socket.socket, sink: socket.socket) -> None:
    try:
        while data := source.recv(65536):
            sink.sendall(data)
    except OSError:
        pass
    finally:
        try:
            sink.shutdown(socket.SHUT_WR)
        except OSError:
            pass


def _bridge(client: socket.socket, connect) -> None:
    try:
        far = connect()
    except OSError:
        client.close()
        return
    back = threading.Thread(target=_pump, args=(far, client), daemon=True)
    back.start()
    _pump(client, far)
    back.join()
    client.close()
    far.close()


def _serve(listener: socket.socket, connect) -> None:
    while True:
        client, _ = listener.accept()
        threading.Thread(target=_bridge, args=(client, connect), daemon=True).start()


def _to_unix(path: str):
    def connect() -> socket.socket:
        far = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        far.connect(path)
        return far

    return connect


def outer(path: str, address: str) -> None:
    host, _, port = address.rpartition(":")
    if os.path.exists(path):
        os.unlink(path)
    listener = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    listener.bind(path)
    listener.listen(64)
    _serve(listener, lambda: socket.create_connection((host, int(port))))


def inner(pairs: list[str], argv: list[str]) -> int:
    for pair in pairs:
        port, _, path = pair.partition("=")
        listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        listener.bind(("127.0.0.1", int(port)))
        listener.listen(64)
        threading.Thread(target=_serve, args=(listener, _to_unix(path)), daemon=True).start()
    child = subprocess.Popen(argv)
    signal.signal(signal.SIGTERM, lambda *_: child.terminate())
    return child.wait()


if __name__ == "__main__":
    if sys.argv[1:2] == ["outer"] and len(sys.argv) == 4:
        outer(sys.argv[2], sys.argv[3])
    elif sys.argv[1:2] == ["inner"] and "--" in sys.argv:
        cut = sys.argv.index("--")
        sys.exit(inner(sys.argv[2:cut], sys.argv[cut + 1 :]))
    else:
        sys.exit(__doc__)
