"""後台 client（更新版：支援 HTML 解析）。"""

from __future__ import annotations

from typing import Any

import requests

from lemon_shared.backend_auth import get_authenticated_session
from apps.order.shared.env_config import base_url
from apps.order.shared.html_parser import parse_purchase_list_html


class BackendClient:
    def __init__(self, region: str, env: str = "prod"):
        self.region = region
        self.env = env
        self.base = base_url(env)
        self.session: requests.Session | None = None

    def login(self) -> requests.Session:
        if self.session is None:
            self.session = get_authenticated_session(self.region, self.env)
        return self.session

    def close(self) -> None:
        if self.session:
            self.session.close()
            self.session = None

    def search_orders(self, params: dict[str, Any] | None = None) -> list[dict]:
        session = self.login()
        url = f"{self.base.rstrip('/')}/purchase"
        resp = session.get(url, params=params or {}, timeout=90)
        resp.raise_for_status()
        try:
            data = resp.json()
            if isinstance(data, list):
                return data
            if isinstance(data, dict) and "data" in data:
                return data["data"] or []
        except Exception:
            pass
        return parse_purchase_list_html(resp.text)

    def __enter__(self):
        self.login()
        return self

    def __exit__(self, *args):
        self.close()
