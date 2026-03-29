# utils/common.py
import time
import logging
import requests
from requests.adapters import HTTPAdapter, Retry

log = logging.getLogger(__name__)

DEFAULT_HEADERS = {
    "User-Agent": "arbi-monitor/1.0 (+https://example.local)"
}

def make_session(
    total_retries: int = 3,
    backoff_factor: float = 0.5,
    status_forcelist=(429, 500, 502, 503, 504),
    timeout: int = 30,
):
    sess = requests.Session()
    adapter = HTTPAdapter(
        max_retries=Retry(
            total=total_retries,
            backoff_factor=backoff_factor,
            status_forcelist=status_forcelist,
            allowed_methods=frozenset(["GET", "POST"]),
            raise_on_status=False,
        )
    )
    sess.headers.update(DEFAULT_HEADERS)
    sess.mount("http://", adapter)
    sess.mount("https://", adapter)
    sess.request_timeout = timeout
    return sess

def get_json(session: requests.Session, url: str, params=None, headers=None, timeout=None):
    h = dict(session.headers)
    if headers:
        h.update(headers)
    resp = session.get(url, params=params, headers=h, timeout=timeout or session.request_timeout)
    resp.raise_for_status()
    return resp.json()

def sleep_s(min_seconds: float):
    try:
        time.sleep(min_seconds)
    except KeyboardInterrupt:
        pass
