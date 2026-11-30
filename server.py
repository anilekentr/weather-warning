import functools
import http.server
import json
import socketserver
import threading
import time
import urllib.parse
import urllib.request

HOST = "127.0.0.1"
PORT = 8000
CACHE_TTL = 1800
_cache = {}
_lock = threading.Lock()
_last_nom_req = 0.0
_last_om_req = 0.0


def cached_fetch(
    cache_key,
    url: str,
    data_bytes: bytes | None = None,
    min_gap: float = 0.0,
    timeout: float = 8.0,
    fallback: dict | None = None,
    kind: str = "other",
) -> tuple[int, dict]:
    global _last_nom_req, _last_om_req
    now = time.time()
    with _lock:
        hit = _cache.get(cache_key)
        if hit and (now - hit["ts"]) < CACHE_TTL:
            return 200, hit["data"]
        if kind == "nom" and min_gap > 0:
            wait = min_gap - (now - _last_nom_req)
            if wait > 0:
                time.sleep(wait)
            _last_nom_req = time.time()
        elif kind == "om" and min_gap > 0:
            wait = min_gap - (now - _last_om_req)
            if wait > 0:
                time.sleep(wait)
            _last_om_req = time.time()

    headers = {
        "User-Agent": "EkenWeatherLocal/1.0 (local-research-app)",
        "Accept": "application/json",
    }
    if data_bytes is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded; charset=UTF-8"

    req = urllib.request.Request(url, data=data_bytes, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status = resp.getcode() or 200
            parsed = json.loads(resp.read().decode("utf-8", errors="replace"))
            if status == 200 and isinstance(parsed, dict):
                with _lock:
                    _cache[cache_key] = {"ts": time.time(), "data": parsed}
            return status, parsed
    except urllib.error.HTTPError as exc:
        stale = None
        with _lock:
            hit = _cache.get(cache_key)
            if hit:
                stale = hit["data"]
        if stale is not None:
            return 200, stale
        body_err = {"error": f"HTTP {exc.code}", "hourly": {"time": []}}
        return exc.code, body_err
    except Exception as exc:
        stale = None
        with _lock:
            hit = _cache.get(cache_key)
            if hit:
                stale = hit["data"]
        if stale is not None:
            return 200, stale
        fb = dict(fallback) if fallback is not None else {"error": str(exc), "hourly": {"time": []}}
        return 200, fb


class Handler(http.server.SimpleHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/overpass":
            length = int(self.headers.get("Content-Length", "0") or "0")
            raw_body = self.rfile.read(length) if length > 0 else b""
            key = ("overpass", hash(raw_body))
            _, payload = cached_fetch(
                key,
                "https://overpass-api.de/api/interpreter",
                data_bytes=raw_body,
                timeout=4.0,
                fallback={"elements": [], "timeout_fallback": True},
                kind="other",
            )
            self._send_json(payload, 200)
            return
        self.send_error(404)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/reverse":
            qs = urllib.parse.parse_qs(parsed.query)
            try:
                lat = float(qs.get("lat", [""])[0])
                lon = float(qs.get("lon", [""])[0])
                zoom = int(qs.get("zoom", ["16"])[0])
            except ValueError:
                self._send_json({"error": "invalid lat/lon"}, 400)
                return

            url = (
                "https://nominatim.openstreetmap.org/reverse?format=jsonv2"
                f"&lat={lat:.3f}&lon={lon:.3f}&zoom={zoom}&addressdetails=1&accept-language=tr"
            )
            _, payload = cached_fetch(
                ("rev", round(lat, 3), round(lon, 3), zoom),
                url,
                min_gap=1.05,
                timeout=5.0,
                fallback={"address": {}},
                kind="nom",
            )
            self._send_json(payload, 200)
            return

        if parsed.path == "/api/ecmwf":
            qs = urllib.parse.parse_qs(parsed.query)
            lat = qs.get("latitude", ["41.0082"])[0]
            lon = qs.get("longitude", ["28.9784"])[0]
            hourly = qs.get("hourly", ["temperature_2m"])[0]
            days = qs.get("forecast_days", ["3"])[0]
            try:
                rlat = round(float(lat), 1)
                rlon = round(float(lon), 1)
            except ValueError:
                rlat, rlon = lat, lon
            om_url = (
                "https://api.open-meteo.com/v1/ecmwf?"
                f"latitude={urllib.parse.quote(str(rlat))}"
                f"&longitude={urllib.parse.quote(str(rlon))}"
                f"&hourly={urllib.parse.quote(hourly)}"
                f"&timezone=auto&forecast_days={urllib.parse.quote(str(days))}"
            )
            status, payload = cached_fetch(
                ("ecmwf", rlat, rlon, hourly, days),
                om_url,
                min_gap=0.4,
                timeout=8.0,
                fallback={"hourly": {"time": []}},
                kind="om",
            )
            self._send_json(payload, status)
            return

        if parsed.path == "/api/overpass":
            qs = urllib.parse.parse_qs(parsed.query)
            q_str = qs.get("data", [""])[0].encode("utf-8")
            key = ("overpass", hash(q_str))
            _, payload = cached_fetch(
                key,
                "https://overpass-api.de/api/interpreter",
                data_bytes=q_str,
                timeout=4.0,
                fallback={"elements": [], "timeout_fallback": True},
                kind="other",
            )
            self._send_json(payload, 200)
            return

        return super().do_GET()

    def log_message(self, format, *args):
        pass


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == "__main__":
    handler = functools.partial(Handler, directory=".")
    with ThreadingHTTPServer((HOST, PORT), handler) as httpd:
        print(f"Serving on http://{HOST}:{PORT}")
        httpd.serve_forever()
