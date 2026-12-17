#!/usr/bin/python3
"""The model gateway: it runs outside the wall, holds the way to a token, and forwards one kind of request.

A run inside the wall has no internet and no credentials. It reaches the model
by POST <anything>/responses on a unix socket bound into the wall; this program
sends that request on to the one configured service with a fresh bearer token
and hands the reply back as it arrives. Nothing else is forwarded.

  gateway.py --socket PATH --log FILE --upstream URL --token-command JSON_ARGV
             [--patience S] [--upstream-timeout S] [--first-pause S] [--longest-pause S]
             [--token-timeout S] [--hold-every S]

Riding out trouble. A model request that fails ends the whole run it belongs
to, so the service's trouble is waited out here. An attempt is made again, with
a fresh token, when it got no reply (the token command failed or printed no
token, the service could not be reached, broke off, or stayed silent for
--upstream-timeout) or got a reply of 404, 429 or 5xx. Before each further attempt
there is a pause: --first-pause, then twice the last one up to --longest-pause,
and never less than a Retry-After the service sent. A further attempt is made
only if its pause ends within --patience of the request's arrival; otherwise the
client is handed the service's last reply, or a 502 when there was none. An
attempt under way is not cut short by --patience: the last one may still take
its --token-timeout and its --upstream-timeout. Any other reply is handed on at
once, whatever its status: a 400, 401, 403, 413 or 422 says the request or the
caller is wrong, and asking again changes nothing. A 404 is ridden out like a 5xx
because the service gives it in passing while the model is up: on 2026-12-12 one
request to /v1/responses got 404 at 18:09:40 while its neighbours got 200 a second
later, and each such 404 had ended a whole run (at 09:02, 16:59 and 18:09). Once a reply has begun to
be handed on it is never asked for again: if the service then breaks off, the
client gets what there was and the connection closes.

The client's own wait. The client (llm_call_library/responses_transport.py)
hangs up when its socket has been silent for 900 seconds, which is shorter than
--patience. So a client that is waiting is sent an interim line, "HTTP/1.1 100
Continue", every --hold-every seconds until its reply begins. HTTP clients skip
such a line, it is no part of the reply, and it starts the client's wait afresh;
--hold-every must stay well under that wait. (A client that asked in HTTP/1.0 is
sent none, because that protocol has none, and is held only as long as its own
wait.) What follows for --upstream-timeout, the longest silence from the service
that one attempt accepts:

- Before a reply begins, the client's wait does not act. The limits are this
  program's: --upstream-timeout on each attempt and --patience on all of them.
- Once a reply has begun, each piece is handed on as it comes, so a silence of
  the service is the same silence for the client and both waits run over the
  same gap. The shorter one ends the reply, and nothing rescues it. With
  --upstream-timeout below the client's wait, this program cuts off a reply the
  client would still have waited for; above it, the client hangs up first and
  this program finds that out on its next write. They are equal by default.

A client that leaves ends its request. When it closes its end while waiting, no
further attempt is made, and the reply of an attempt already under way is closed
unread when it comes. When a write to it fails mid-reply, the connection to the
service is closed at once and nothing more is read from it.

The log holds a line for each attempt and a line for each request, each with
when it was written and the path. An attempt's line has attempt (its number,
from 1), the status the service gave or failed with the type of the failure,
the seconds until that was known, and retry_in when another attempt follows
after that many seconds. A request's line has no attempt. It is written when
the request ends and has, as it always had, the status the client was answered
with, the bytes each way and the seconds since the request arrived; and with
them attempts, gave_up when the patience ran out, failed when the service never
replied or broke off mid-reply, and client_gone when the client had left (with
no status when it left before any reply). A refused request has its one line,
as before. A request the service answered with 200 also has usage: the token
counts the reply itself states (input_tokens, output_tokens, total_tokens, and
reasoning_tokens and cached_tokens where the reply gives them), so what a run
cost can be added up outside the wall. They are read from a copy of the reply
kept only until the request ends, and a reply longer than KEPT bytes, or one
that states no counts, has none. The log never holds a token, a question or an
answer, nor anything the token command printed.
"""

from __future__ import annotations

import argparse
import json
import os
import socket
import socketserver
import subprocess
import threading
import time
from email.utils import parsedate_to_datetime
from http.client import HTTPException
from http.server import BaseHTTPRequestHandler
from urllib.error import HTTPError
from urllib.request import Request, urlopen

# The settings. Each is a number of seconds and an option of the command line: PATIENCE is --patience.
PATIENCE = 30 * 60.0  # how long after a request arrives a further attempt at it may still begin
UPSTREAM_TIMEOUT = 900.0  # the longest silence from the service that one attempt accepts
FIRST_PAUSE = 5.0  # the pause after the first failed attempt; each later pause is twice the one before
LONGEST_PAUSE = 60.0  # the longest that pause grows to
TOKEN_TIMEOUT = 120.0  # how long the token command may take
HOLD_EVERY = 300.0  # how often a waiting client is sent an interim line; well under the client's own wait
KEPT = 8 << 20  # bytes of a reply kept until its request ends, to read the token counts it states

SETTINGS: dict = {}
_LOG = threading.Lock()


def _log(**fields) -> None:
    with _LOG, open(SETTINGS["log"], "a", encoding="utf-8") as log:
        log.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%S"), **fields}) + "\n")


def _since(start: float) -> float:
    return round(time.monotonic() - start, 1)


def _kind(failed: BaseException) -> str:
    """The failure's type, and for a failure that wraps another the type of that one.

    Never its words: they are not ours, and could quote what was sent.
    """

    reason = getattr(failed, "reason", None)
    return type(reason if isinstance(reason, BaseException) else failed).__name__


def _usage(kept: bytes) -> dict:
    """The token counts a reply states, as numbers under "usage"; nothing when it states none.

    Only whole numbers under the names the service uses for counts are taken: no word of the reply is.
    """

    try:
        said = json.loads(kept).get("usage")
    except (ValueError, AttributeError):
        return {}
    if not isinstance(said, dict):
        return {}

    def count(holder, *names) -> int | None:
        for name in names:
            value = holder.get(name) if isinstance(holder, dict) else None
            if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                return value
        return None

    counts = {
        "input_tokens": count(said, "input_tokens", "prompt_tokens"),
        "output_tokens": count(said, "output_tokens", "completion_tokens"),
        "total_tokens": count(said, "total_tokens"),
        "reasoning_tokens": count(said.get("output_tokens_details"), "reasoning_tokens"),
        "cached_tokens": count(said.get("input_tokens_details"), "cached_tokens"),
    }
    counts = {name: value for name, value in counts.items() if value is not None}
    return {"usage": counts} if counts else {}


class _NoToken(Exception):
    """The token command gave no token. The words say how, and never what the command printed."""


def _token() -> str:
    try:
        done = subprocess.run(SETTINGS["token_command"], capture_output=True, timeout=SETTINGS["token_timeout"])
    except (OSError, subprocess.TimeoutExpired) as failed:
        raise _NoToken(type(failed).__name__) from None
    if done.returncode:
        raise _NoToken(f"exit {done.returncode}")
    token = done.stdout.decode("ascii", "replace").strip()
    # Anything but one printable word is not sent: the HTTP library refuses such a header in words that quote it.
    if len(token.split()) != 1 or not (token.isascii() and token.isprintable()):
        raise _NoToken("did not print one token")
    return token


def _retry_after(reply) -> float:
    """The seconds a reply's Retry-After asks for, given as a count or as a date; 0.0 when it has none."""

    said = (reply.headers.get("Retry-After") or "").strip()
    if said.isascii() and said.isdigit():
        return float(said)
    try:
        return max(0.0, parsedate_to_datetime(said).timestamp() - time.time())
    except (TypeError, ValueError):
        return 0.0


class _Hold(threading.Thread):
    """Keeps a waiting client, from its request until its reply begins.

    About once a second it looks whether the client is still there, and every
    HOLD_EVERY seconds it sends the interim line. Only this thread writes to
    the client until ``stop`` has returned, and after that it writes nothing.
    """

    def __init__(self, connection: socket.socket, interim: bool) -> None:
        super().__init__(daemon=True)
        self._connection, self._interim = connection, interim
        self._over = threading.Event()
        self.gone = threading.Event()

    def run(self) -> None:
        told = time.monotonic()
        while not self._over.wait(min(1.0, SETTINGS["hold_every"])):
            try:
                try:
                    # The clients of this gateway close their end only when they leave.
                    left = self._connection.recv(1, socket.MSG_PEEK | socket.MSG_DONTWAIT) == b""
                except BlockingIOError:
                    left = False  # open and silent, as a waiting client is
                if not left and self._interim and time.monotonic() - told >= SETTINGS["hold_every"]:
                    self._connection.sendall(b"HTTP/1.1 100 Continue\r\n\r\n")
                    told = time.monotonic()
            except OSError:
                left = True
            if left:
                self.gone.set()
                return

    def stop(self) -> bool:
        """End it; says whether the client is still there."""

        self._over.set()
        self.join()
        return not self.gone.is_set()


class Handler(BaseHTTPRequestHandler):
    def address_string(self) -> str:
        return "wall"

    def log_message(self, *args) -> None:
        pass

    def _refuse(self) -> None:
        _log(path=self.path, method=self.command, status=404, refused=True)
        self.send_error(404, "only POST <base>/responses is forwarded")

    do_GET = do_PUT = do_DELETE = do_PATCH = do_HEAD = _refuse

    def _attempt(self, body: bytes):
        """Ask the service once: its reply, open and unread, whatever its status; or None and what failed."""

        try:
            request = Request(
                SETTINGS["upstream"].rstrip("/") + "/responses", data=body, method="POST",
                headers={"Content-Type": "application/json", "Accept": self.headers.get("Accept") or "application/json",
                         "Authorization": "Bearer " + _token(), "User-Agent": "openchia"},
            )
            return urlopen(request, timeout=SETTINGS["upstream_timeout"]), ""  # noqa: S310 - the address is this gateway's configuration
        except HTTPError as reply:
            return reply, ""
        except _NoToken as how:
            return None, f"token command: {how}"
        except (OSError, HTTPException) as failed:
            return None, _kind(failed)

    def _pass_on(self, reply) -> dict:
        """Hand the reply to the client as it arrives; returns what the log says of that."""

        sent, how, kept = 0, {}, bytearray()
        try:
            self.send_response(reply.status)
            self.send_header("Content-Type", reply.headers.get("Content-Type") or "application/json")
            self.send_header("Connection", "close")
            self.end_headers()
            while True:
                try:
                    chunk = reply.read1(65536)
                except (OSError, HTTPException) as broke:
                    how = {"failed": _kind(broke)}
                    break
                if not chunk:
                    break
                if len(kept) <= KEPT:
                    kept += chunk
                self.wfile.write(chunk)
                self.wfile.flush()
                sent += len(chunk)
        except OSError as gone:  # a write to the client failed
            how = {"client_gone": type(gone).__name__}
        finally:
            reply.close()
        counted = _usage(bytes(kept)) if reply.status == 200 and not how and len(kept) <= KEPT else {}
        return {"answered_bytes": sent, **counted, **how}

    def _say_no_reply(self, attempts: int, failed: str) -> dict:
        try:
            self.send_error(502, f"no reply from the model service in {attempts} attempts: {failed}")
        except OSError as gone:
            return {"client_gone": type(gone).__name__}
        return {}

    def do_POST(self) -> None:
        if not self.path.split("?")[0].rstrip("/").endswith("/responses"):
            return self._refuse()
        self.close_connection = True
        arrived = time.monotonic()
        body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
        hold = _Hold(self.connection, interim=self.request_version != "HTTP/1.0")
        hold.start()
        reply, attempt, pause, wait = None, 0, SETTINGS["first_pause"], 0.0
        while not hold.gone.wait(wait):  # the pause before a further attempt, cut short when the client leaves
            attempt += 1
            began = time.monotonic()
            reply, failed = self._attempt(body)
            poor = reply is None or reply.status in (404, 429) or reply.status >= 500
            wait = pause if reply is None else max(pause, _retry_after(reply))
            again = poor and not hold.gone.is_set() and time.monotonic() - arrived + wait <= SETTINGS["patience"]
            _log(path=self.path, attempt=attempt, **({"failed": failed} if reply is None else {"status": reply.status}),
                 seconds=_since(began), **({"retry_in": round(wait, 1)} if again else {}))
            if not again:
                break
            if reply is not None:
                reply.close()
            pause = min(pause * 2, SETTINGS["longest_pause"])
        if not hold.stop():
            if reply is not None:
                reply.close()
            how = {"client_gone": "closed while waiting"}
        elif reply is None:
            how = {"status": 502, "failed": failed, "gave_up": True, **self._say_no_reply(attempt, failed)}
        else:
            how = {"status": reply.status, **({"gave_up": True} if poor else {}), **self._pass_on(reply)}
        _log(path=self.path, **how, attempts=attempt, asked_bytes=len(body), seconds=_since(arrived))


class Server(socketserver.ThreadingMixIn, socketserver.UnixStreamServer):
    daemon_threads = True
    request_queue_size = 64


def _seconds(text: str) -> float:
    value = float(text)
    if not value > 0:
        raise argparse.ArgumentTypeError("a number of seconds above zero")
    return value


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ("--socket", "--log", "--upstream", "--token-command"):
        parser.add_argument(name, required=True)
    for name, default in (("--patience", PATIENCE), ("--upstream-timeout", UPSTREAM_TIMEOUT), ("--first-pause", FIRST_PAUSE),
                          ("--longest-pause", LONGEST_PAUSE), ("--token-timeout", TOKEN_TIMEOUT), ("--hold-every", HOLD_EVERY)):
        parser.add_argument(name, type=_seconds, default=default)
    args = parser.parse_args()
    SETTINGS.update(vars(args), token_command=json.loads(args.token_command))
    if os.path.exists(args.socket):
        os.unlink(args.socket)
    Server(args.socket, Handler).serve_forever()
