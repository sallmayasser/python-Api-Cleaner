from data_fetcher import fetch_data


def test_fetch_data_valid_url(monkeypatch):
    class MockResponse:
        def json(self): return [{"id": 1}, {"id": 2}]
        def raise_for_status(self): pass
    monkeypatch.setattr("requests.get", lambda url, timeout: MockResponse())
    data = fetch_data("http://fakeapi.com", limit=1)
    assert len(data) == 1
