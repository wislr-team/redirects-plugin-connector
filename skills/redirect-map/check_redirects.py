"""Tests every redirect in a match file against the live site.

    python check_redirects.py matches.csv --out results.csv

Reads a CSV with an old URL and a new URL in each row (the "matches" file or
the Shopify import file from Redirects), requests each old URL, follows the
redirects one hop at a time, and writes one result row per URL.

Needs Python 3.8 or later and nothing else. It only sends GET requests and
changes nothing on any site.
"""

import argparse
import csv
import http.client
import ssl
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlsplit, urlunsplit

OLD_NAMES = ("old", "origin", "source", "from", "redirect from", "url")
NEW_NAMES = ("best_match_url", "new", "destination", "target", "to", "redirect to", "match")
AGENT = "redirect-check/1.0 (tests a site's own redirect map)"
MAX_HOPS = 8


def find_columns(header):
    """The positions of the old and new URL columns, by their names."""
    names = [cell.strip().lower() for cell in header]

    def pick(wanted, skip=None):
        for want in wanted:
            for i, name in enumerate(names):
                if i != skip and (name == want or name.startswith(want + " ") or name.startswith(want + "_")):
                    return i
        return None

    old = pick(OLD_NAMES)
    new = pick(NEW_NAMES, skip=old)
    return old, new


def read_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        rows = [row for row in csv.reader(handle) if row and any(cell.strip() for cell in row)]
    if not rows:
        sys.exit("The file has no rows.")
    old, new = find_columns(rows[0])
    if old is None or new is None:
        # No header that names them: take the first two columns as they are.
        looks_like_data = rows[0][0].strip().startswith(("http", "/"))
        old, new = 0, 1
        if not looks_like_data:
            rows = rows[1:]
    else:
        rows = rows[1:]
    pairs = []
    for row in rows:
        if len(row) <= max(old, new):
            continue
        source, target = row[old].strip(), row[new].strip()
        if source and target:
            pairs.append((source, target))
    return pairs


def absolute(url, base):
    """A path such as /old-page becomes a full address on the base host."""
    if url.startswith(("http://", "https://")):
        return url
    return urljoin(base, url)


def same_page(a, b):
    """Whether two addresses are the same page: the scheme's case, a www prefix and a trailing slash are let pass."""
    def key(url):
        parts = urlsplit(url)
        host = parts.netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        return host, parts.path.rstrip("/") or "/", parts.query
    return key(a) == key(b)


def fetch(url, timeout, host_override=None, extra=None):
    """One GET with no redirect followed. Returns (status, Location or None)."""
    parts = urlsplit(url)
    host = host_override or parts.netloc
    if parts.scheme == "https":
        conn = http.client.HTTPSConnection(host, timeout=timeout, context=ssl.create_default_context())
    else:
        conn = http.client.HTTPConnection(host, timeout=timeout)
    try:
        path = urlunsplit(("", "", parts.path or "/", parts.query, ""))
        headers = {"Host": parts.netloc, "User-Agent": AGENT, "Accept": "text/html,*/*"}
        headers.update(extra or {})
        conn.request("GET", path, headers=headers)
        response = conn.getresponse()
        response.read(0)
        return response.status, response.getheader("Location")
    finally:
        conn.close()


def check(pair, base, new_base, timeout, host_override, old_host, extra=None):
    source, target = pair
    start = absolute(source, base)
    expected = absolute(target, new_base)
    url, seen, hops, first_status = start, {start}, 0, None
    try:
        while True:
            # Only requests for the old site's host go to the override host.
            override = host_override if urlsplit(url).netloc.lower() == old_host else None
            status, location = fetch(url, timeout, override, extra)
            if first_status is None:
                first_status = status
            if status in (301, 302, 303, 307, 308) and location:
                hops += 1
                url = urljoin(url, location)
                if url in seen:
                    return source, target, "loop", first_status, hops, url
                if hops > MAX_HOPS:
                    return source, target, "chain", first_status, hops, url
                seen.add(url)
                continue
            break
    except Exception as fault:  # A timeout, a refused connection, a certificate fault.
        return source, target, "error", first_status or "", hops, f"{type(fault).__name__}: {fault}"

    if hops == 0:
        result = "missing" if status in (404, 410) else "not_redirected" if status < 400 else "error"
    elif status >= 400:
        result = "broken_destination"
    elif not same_page(url, expected):
        result = "wrong_page"
    elif hops > 1:
        result = "chain"
    elif first_status in (302, 303, 307):
        result = "temporary"
    else:
        result = "ok"
    return source, target, result, first_status, hops, url


def main():
    parser = argparse.ArgumentParser(description="Test every redirect in a match file against the live site.")
    parser.add_argument("file", help="CSV with an old URL and a new URL in each row")
    parser.add_argument("--out", default="redirect-check-results.csv", help="where to write the results")
    parser.add_argument("--base", help="the old site's address, such as https://www.example.com, for files that hold paths only")
    parser.add_argument("--new-base", help="the new site's address, when it differs from the old one and the file holds paths only")
    parser.add_argument("--host", help="send the old site's requests to this host instead, such as a staging server")
    parser.add_argument("--header", action="append", default=[], metavar="NAME: VALUE", help="a header to send with every request, such as a crawler access signature; can be given more than once")
    parser.add_argument("--workers", type=int, default=4, help="requests at one time (default 4)")
    parser.add_argument("--timeout", type=float, default=15, help="seconds to wait for each answer (default 15)")
    parser.add_argument("--limit", type=int, help="test only the first N rows")
    args = parser.parse_args()

    extra = {}
    for item in args.header:
        name, sep, value = item.partition(":")
        if not sep or not name.strip():
            sys.exit(f"--header takes NAME: VALUE, and got {item!r}.")
        extra[name.strip()] = value.strip()

    pairs = read_rows(args.file)
    if args.limit:
        pairs = pairs[: args.limit]
    if not pairs:
        sys.exit("No rows with both an old URL and a new URL.")

    base = args.base
    if not base:
        first_full = next((old for old, _ in pairs if old.startswith(("http://", "https://"))), None)
        if not first_full:
            sys.exit("The old URLs are paths. Give the old site's address with --base.")
        parts = urlsplit(first_full)
        base = f"{parts.scheme}://{parts.netloc}"
    old_host = urlsplit(base).netloc.lower()

    started = time.time()
    counts = Counter()
    with open(args.out, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["old_url", "expected_url", "result", "first_status", "hops", "final_url_or_fault"])
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            jobs = pool.map(lambda pair: check(pair, base, args.new_base or base, args.timeout, args.host, old_host, extra), pairs)
            for done, row in enumerate(jobs, 1):
                writer.writerow(row)
                counts[row[2]] += 1
                if done % 500 == 0:
                    print(f"{done:,} of {len(pairs):,} tested", file=sys.stderr)

    print(f"Tested {len(pairs):,} old URLs in {time.time() - started:.0f} seconds. Results: {args.out}")
    for result, count in counts.most_common():
        print(f"  {result}: {count:,}")
    return 0 if counts["ok"] == len(pairs) else 1


if __name__ == "__main__":
    sys.exit(main())
