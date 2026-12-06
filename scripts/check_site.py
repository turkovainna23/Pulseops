#!/usr/bin/env python3
"""Check that a site responds with HTTP 200.

Usage:
    python scripts/check_site.py https://example.com --timeout 10
"""
import argparse
import logging
import sys
import time

import requests

logger = logging.getLogger("check_site")


def check_site(url, timeout=10.0):
    """Return (ok, status_code, elapsed_seconds); status_code is None on network errors."""
    start = time.monotonic()
    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException as exc:
        elapsed = time.monotonic() - start
        logger.error("request to %s failed: %s", url, exc)
        return False, None, elapsed
    elapsed = time.monotonic() - start
    return response.status_code == 200, response.status_code, elapsed


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Check that a site responds with HTTP 200.")
    parser.add_argument("url", nargs="?", default="https://example.com", help="URL to check")
    parser.add_argument("--timeout", type=float, default=10.0, help="timeout in seconds")
    parser.add_argument("-v", "--verbose", action="store_true", help="debug logging")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    ok, status, elapsed = check_site(args.url, args.timeout)
    if ok:
        logger.info("OK: %s -> %s (%.3fs)", args.url, status, elapsed)
        return 0
    logger.error("FAIL: %s -> %s (%.3fs)", args.url, status, elapsed)
    return 1


if __name__ == "__main__":
    sys.exit(main())