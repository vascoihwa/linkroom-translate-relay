#!/usr/bin/env python3
"""Linkroom Muse feed translation API client.

Uses the registered custom.linkroom-muse credential via a surrogate
from dynamic_credentials.py. The real token is never in this file.
Requests go through the Tailscale tunnel proxy (HTTPS_PROXY port 3130)
because g3s.tail90538e.ts.net is only reachable on the user's tailnet.
"""
import json
import os
import sys
import urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_response_body

BASE = "https://g3s.tail90538e.ts.net"
HOSTS = ["g3s.tail90538e.ts.net"]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise RuntimeError("redirect refused, verify the endpoint")


def _opener():
    https_proxy = os.environ.get("HTTPS_PROXY", "")
    tunnel = https_proxy.rsplit(":", 1)[0] + ":3130" if ":" in https_proxy else https_proxy
    return urllib.request.build_opener(
        NoRedirect(),
        urllib.request.ProxyHandler({"http": tunnel, "https": tunnel}),
    )


def _request(method, path, body=None):
    url = BASE + path
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    if body is not None:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.linkroom-muse", allowed_hosts=HOSTS)
    with _opener().open(req, timeout=30) as resp:
        raw = read_response_body(resp)
        return resp.status, json.loads(raw.decode("utf-8")) if raw else {}


def main(argv):
    if len(argv) < 2:
        print("usage: linkroom_muse.py queue|results [json-file]", file=sys.stderr)
        return 2
    cmd = argv[1]
    try:
        if cmd == "queue":
            status, payload = _request("GET", "/api/feed/muse/queue")
        elif cmd == "results":
            if len(argv) < 3:
                print("results needs a JSON body file", file=sys.stderr)
                return 2
            with open(argv[2], "r", encoding="utf-8") as f:
                body = json.load(f)
            status, payload = _request("POST", "/api/feed/muse/results", body)
        else:
            print(f"unknown command: {cmd}", file=sys.stderr)
            return 2
    except Exception as exc:  # noqa: BLE001 - surface the failure plainly
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps({"http_status": status, "body": payload}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
