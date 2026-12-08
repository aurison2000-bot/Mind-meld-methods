#!/usr/bin/env python3
"""Does each cited link open? LIVE / DEAD / LIKELY_HALLUCINATED / UNKNOWN.

The method is urlhealth's (Delip Rao, MIT,
https://github.com/delip/urlhealth; paper arXiv 2604.03173, which found 3-13% of
AI-cited URLs never existed). Ported to the standard library because urlhealth 0.1.0
needs `requests` and Python 3.10+; this runs on a stock Python 3.9.

Two changes from urlhealth, both for made-up links:
  - 410 counts like 404.
  - a host that doesn't resolve is LIKELY_HALLUCINATED when Wayback has nothing either
    (urlhealth calls it UNKNOWN). It asks for the page first and reads the error, because
    inside Claude Code's sandbox DNS goes through a proxy and a plain lookup fails for
    every host (measured 2026-10-16: Wikipedia read as "no such host").
A 403 / 429 / timeout stays UNKNOWN: the site refused the checker, which proves nothing.

Usage: link_check.py URL [URL ...]   -> one JSON line per URL
"""
import json, re, socket, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}
WAYBACK_API = "https://archive.org/wayback/available?url="
URL_RE = re.compile(r"https?://[^\s<>()\[\]\"'`|]+")
SKIP_HOSTS = re.compile(r"^(localhost|127\.|0\.0\.0\.0|10\.|192\.168\.|100\.\d+\.|\[?::1)|\.local$|\.ts\.net$")


def find_urls(text):
    """External links cited in prose (code blocks and inline code are skipped)."""
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    seen = []
    for u in URL_RE.findall(text):
        u = u.rstrip(".,;:!?*_~")
        host = urllib.parse.urlsplit(u).hostname or ""
        if host and "." in host and not SKIP_HOSTS.search(host) and u not in seen:
            seen.append(u)
    return seen


class _Follow308(urllib.request.HTTPRedirectHandler):
    """Python 3.9 doesn't follow 308 (added in 3.11); claude.com uses it."""
    def http_error_308(self, req, fp, code, msg, headers):
        return self.http_error_301(req, fp, 301, msg, headers)

_OPENER = urllib.request.build_opener(_Follow308)


def _status(url, method, timeout):
    req = urllib.request.Request(url, headers=HEADERS, method=method)
    try:
        with _OPENER.open(req, timeout=timeout) as r:                 # follows redirects
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def _wayback(url, timeout):
    try:
        with urllib.request.urlopen(WAYBACK_API + urllib.parse.quote(url, safe=""), timeout=timeout) as r:
            snap = json.load(r).get("archived_snapshots", {}).get("closest", {})
            return snap.get("url") if snap.get("available") else None
    except Exception:
        return None


def _no_such_host(err):
    """Direct: the DNS lookup failed. Behind a proxy (Claude Code's sandbox): the tunnel got 502."""
    reason = getattr(err, "reason", err)
    return isinstance(reason, socket.gaierror) or "Tunnel connection failed: 502" in str(reason)


def _unreachable(err):
    """This machine can't reach the web: the sandbox proxy refused the host, or there is no route."""
    r = str(getattr(err, "reason", err))
    return ("Tunnel connection failed: 403" in r or "allowed_domains" in r or "Network is unreachable" in r
            or "No route to host" in r)


def inspect(url, timeout=8):
    out = {"url": url, "url_status": "UNKNOWN", "status_code": None, "wayback_url": None}
    try:
        code = _status(url, "HEAD", timeout)
        if code in (403, 405, 501):
            code = _status(url, "GET", timeout)
    except Exception as e:
        if _no_such_host(e):
            out["status_code"] = "no such host"
            out["wayback_url"] = _wayback(url, timeout)
            out["url_status"] = "DEAD" if out["wayback_url"] else "LIKELY_HALLUCINATED"
        if _unreachable(e):                                           # no network from here is "couldn't check",
            out["url_status"] = "UNREACHABLE"                         # never a quiet pass
            out["status_code"] = "no network"
        return out                                                    # timeout, TLS, reset: UNKNOWN
    out["status_code"] = code
    if 200 <= code < 300:
        out["url_status"] = "LIVE"
    elif code in (404, 410):
        out["wayback_url"] = _wayback(url, timeout)
        out["url_status"] = "DEAD" if out["wayback_url"] else "LIKELY_HALLUCINATED"
    return out


def inspect_all(urls, timeout=8, limit=20):
    with ThreadPoolExecutor(max_workers=8) as ex:
        return list(ex.map(lambda u: inspect(u, timeout), urls[:limit]))


if __name__ == "__main__":
    for r in inspect_all(sys.argv[1:]):
        print(json.dumps(r))
