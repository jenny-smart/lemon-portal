"""地區後台登入（tool 系統，lemon-portal 版本）。"""

from __future__ import annotations

from lemon_shared.backend_auth import get_authenticated_session, get_region_credentials


def get_tool_backend_session(region: str):
    return get_authenticated_session(region)


def get_tool_region_credentials(region: str) -> tuple[str, str]:
    return get_region_credentials(region)
