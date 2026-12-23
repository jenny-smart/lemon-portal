"""帶配額節流的 Google Sheets client。"""

from __future__ import annotations

import json
import time
from typing import Any

import gspread
from google.oauth2.service_account import Credentials
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class QuotaHTTPClient:
    """讀／寫各自至少間隔 2 秒，429 指數退避。"""

    def __init__(self, session):
        self._session = session
        self._last_read = 0.0
        self._last_write = 0.0
        self._min_interval = 2.0

    def request(self, method, url, **kwargs):
        is_write = method.upper() in ("POST", "PUT", "PATCH", "DELETE")
        last = self._last_write if is_write else self._last_read
        elapsed = time.time() - last
        if elapsed < self._min_interval:
            time.sleep(self._min_interval - elapsed)

        resp = self._session.request(method, url, **kwargs)

        now = time.time()
        if is_write:
            self._last_write = now
        else:
            self._last_read = now

        return resp


def build_client(service_account_json: str | dict) -> gspread.Client:
    """建立帶配額節流的 gspread client。

    Args:
        service_account_json: 服務帳號 JSON 字串或 dict。
    """
    if isinstance(service_account_json, str):
        info = json.loads(service_account_json)
    else:
        info = service_account_json

    scopes = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive",
    ]
    creds = Credentials.from_service_account_info(info, scopes=scopes)

    client = gspread.authorize(creds)

    # 套用配額節流
    session = client.http_client.session
    adapter = HTTPAdapter(
        max_retries=Retry(
            total=7,
            backoff_factor=1.5,
            status_forcelist=[429],
            allowed_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
        )
    )
    session.mount("https://", adapter)
    client.http_client = QuotaHTTPClient(session)

    return client
