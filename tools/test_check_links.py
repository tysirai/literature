"""Self-check of tools/check_links.py with a small web server on this computer. Usage: python tools/test_check_links.py"""

import http.server
import threading

import check_links as c


class Site(http.server.BaseHTTPRequestHandler):
    def answer(self):
        code = {"/ok": 200, "/gone": 404, "/no": 403, "/moved": 301, "/many": 429, "/get": 200 if self.command == "GET" else 405}[self.path]
        self.send_response(code)
        if code == 301:
            self.send_header("Location", "/ok")
        self.send_header("Content-Length", "0")
        self.end_headers()

    do_GET = do_HEAD = answer

    def log_message(self, *args):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
threading.Thread(target=server.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{server.server_port}"
quick = lambda url: c.status(url, wait=0)  # noqa: E731
found = {f"{base}/{name}": [f"t/{name}.yaml (code)"] for name in ("ok", "gone", "no", "moved", "many", "get")}
state = c.check(found, 0, quick)
assert {u.rsplit("/", 1)[1]: s for u, s in state.items()} == {"ok": "ok", "gone": "not found", "no": "HTTP 403", "moved": "ok", "many": "HTTP 429", "get": "ok"}, state
server.shutdown()
server.server_close()
assert quick(f"{base}/ok") not in ("ok", "not found")  # no answer is unknown, not dead

first = c.report(found, state, set(), "2027-01-01")
assert f"## {c.DEAD} (0)" in first and f"## {c.ONCE} (1)" in first and f"## {c.UNKNOWN} (2)" in first
assert c.missing_before(first) == {f"{base}/gone"}  # an unknown address is not counted
second = c.report(found, state, c.missing_before(first), "2027-02-01")
assert f"## {c.DEAD} (1)" in second and f"## {c.ONCE} (0)" in second
third = c.report(found, state, c.missing_before(second), "2027-03-01")
assert f"## {c.DEAD} (1)" in third  # stays dead
assert f"## {c.DEAD} (0)" in c.report(found, {**state, f"{base}/gone": "ok"}, c.missing_before(third), "2027-04-01")
many = {f"https://x.org/{i}": ["t/a.yaml (code)"] for i in range(3000)}
assert len(c.report(many, dict.fromkeys(many, "HTTP 403"), set(), "2027-01-01")) < 65536
print("check_links: ok")
