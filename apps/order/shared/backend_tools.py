"""地區後台登入相關（lemon-portal 版本）。

使用 lemon_shared.backend_auth。
"""

from __future__ import annotations

from lemon_shared.backend_auth import get_authenticated_session, get_region_credentials


def get_order_backend_session(region: str):
    """取得指定地區已登入的 session。"""
    return get_authenticated_session(region)


def get_order_region_credentials(region: str) -> tuple[str, str]:
    """取得指定地區帳密。"""
    return get_region_credentials(region)
