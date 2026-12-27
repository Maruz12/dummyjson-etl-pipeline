from src.program import extract

def test_paginacja(monkeypatch):
    def fake_get(url, params=None, **kwargs):
        skip = params.get("skip", 0) if params else 0

        class FakeResponse:
            def raise_for_status(self):
                pass

            def json(self):
                if skip == 0:
                    return {
                        "carts": [{"id": 1}, {"id": 2}],
                        "total": 3,
                        "skip": 0,
                        "limit": 2,
                    }
                return {
                    "carts": [{"id": 3}],
                    "total": 3,
                    "skip": 2,
                    "limit": 2,
                }

        return FakeResponse()

    monkeypatch.setattr("requests.get", fake_get)

    data = extract("https://dummyjson.com/carts", limit=2)
    assert len(data) == 3