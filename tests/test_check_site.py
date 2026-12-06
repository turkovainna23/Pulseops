import requests

from scripts import check_site as cs


class FakeResponse:
    def __init__(self, status_code):
        self.status_code = status_code


def test_check_site_ok(monkeypatch):
    monkeypatch.setattr(cs.requests, "get", lambda url, timeout: FakeResponse(200))
    ok, status, elapsed = cs.check_site("https://example.com")
    assert ok is True
    assert status == 200
    assert elapsed >= 0


def test_check_site_server_error(monkeypatch):
    monkeypatch.setattr(cs.requests, "get", lambda url, timeout: FakeResponse(503))
    ok, status, _ = cs.check_site("https://example.com")
    assert ok is False
    assert status == 503


def test_check_site_network_error(monkeypatch):
    def boom(url, timeout):
        raise requests.ConnectionError("boom")

    monkeypatch.setattr(cs.requests, "get", boom)
    ok, status, _ = cs.check_site("https://example.com")
    assert ok is False
    assert status is None


def test_main_exit_codes(monkeypatch):
    monkeypatch.setattr(cs, "check_site", lambda url, timeout: (True, 200, 0.1))
    assert cs.main(["https://example.com"]) == 0
    monkeypatch.setattr(cs, "check_site", lambda url, timeout: (False, 503, 0.1))
    assert cs.main(["https://example.com"]) == 1