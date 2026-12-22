"""Verify buyer authentication without signing or submitting any payment."""
import base64
from getpass import getpass
import json
import re
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

URL = "https://api.semui-ai.com/limited/v1/pii/mask"


class RejectRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def main():
    token = getpass("SEMUI buyer API token (hidden): ").strip()
    if not re.fullmatch(r"semui-k-[A-Za-z0-9_-]{43}", token):
        raise SystemExit("Unexpected token format")
    data = json.dumps({"text": "これは架空の接続テストです。", "mode": "label"},
                      ensure_ascii=False).encode("utf-8")
    request = Request(URL, data=data, headers={
        "Authorization": "Bearer " + token,
        "Content-Type": "application/json",
    })
    opener = build_opener(ProxyHandler({}), RejectRedirect())
    try:
        with opener.open(request, timeout=15) as response:
            raise SystemExit(f"Unexpected HTTP {response.status}")
    except HTTPError as response:
        with response:
            if response.code == 401:
                raise SystemExit("HTTP 401: check the token, its expiry, or revocation")
            if response.code != 402:
                raise SystemExit(f"Unexpected HTTP {response.code}")
            offer = json.loads(base64.b64decode(response.headers["Payment-Required"], validate=True))
    if offer["resource"]["url"] != URL:
        raise SystemExit("Unexpected x402 resource")
    print("HTTP 402: authentication succeeded. No payment signature was sent.")


if __name__ == "__main__":
    main()
