from httpx import Client


class RequestService:
    _timeout = 10

    def __init__(self):
        self.client = Client(timeout=self._timeout)

    def get(self, url: str, params: dict = None):
        with self.client as client:
            response = client.get(url, params=params)
            response.raise_for_status()
            return response.json()