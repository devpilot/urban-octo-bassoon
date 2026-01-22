import requests
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class APIClient:
    def __init__(self, base_url: str, timeout: int = 10):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method, endpoint, headers=None, json=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"Sending {method} request to: {url}")
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                json=json,
                timeout=self.timeout,
            )
            logger.info(f"Received response: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise

    def get(self, endpoint, headers=None):
        return self._request("GET", endpoint, headers=headers)

    def post(self, endpoint, headers=None, json=None):
        return self._request("POST", endpoint, headers=headers, json=json)

    def put(self, endpoint, headers=None, json=None):
        return self._request("PUT", endpoint, headers=headers, json=json)

    def patch(self, endpoint, headers=None, json=None):
        return self._request("PATCH", endpoint, headers=headers, json=json)

    def delete(self, endpoint, headers=None):
        return self._request("DELETE", endpoint, headers=headers)
