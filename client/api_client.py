import requests


class APIClient:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method, endpoint, headers=None, json=None):
        url = f"{self.base_url}{endpoint}"
        response = requests.request(
            method=method,
            url=url,
            headers=headers,
            json=json,
            timeout=self.timeout,
        )
        return response

    def get(self, endpoint, headers=None):
        return self._request("GET", endpoint, headers=headers)

    def post(self, endpoint, headers=None, json=None):
        return self._request("POST", endpoint, headers=headers, json=json)

    def put(self, endpoint, headers=None, json=None):
        return self._request("PUT", endpoint, headers=headers, json=json)

    def delete(self, endpoint, headers=None):
        return self._request("DELETE", endpoint, headers=headers)
