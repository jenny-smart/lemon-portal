"""後台 session 與簡易查詢（lemon-portal 版本）。

使用 lemon_shared.backend_auth 登入，提供基本訂單查詢。
"""

from __future__ import annotations

from typing import Any

import requests

from lemon_shared.backend_auth import get_authenticated_session
from apps.order.shared.env_config import base_url


class BackendClient:
    """簡易後台 client。"""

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
        """簡易訂單搜尋。回傳 JSON list（若後台回傳 HTML 則回空）。"""
        session = self.login()
        url = f"{self.base.rstrip('/')}/purchase"
        resp = session.get(url, params=params or {}, timeout=60)
        resp.raise_for_status()
        try:
            data = resp.json()
            if isinstance(data, list):
                return data
            if isinstance(data, dict) and "data" in data:
                return data["data"] or []
        except Exception:
            pass
        return []

    def __enter__(self):
        self.login()
        return self

    def __exit__(self, *args):
        self.close()


def search_unpaid_orders(region: str, env: str = "prod", limit: int = 20) -> list[dict]:
    """查詢待付款訂單（簡易版）。"""
    with BackendClient(region, env) as client:
        return client.search_orders({"status": "unpaid", "limit": limit})
