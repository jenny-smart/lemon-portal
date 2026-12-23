"""地區後台登入（salary 系統，lemon-portal 版本）。"""

from __future__ import annotations

from lemon_shared.backend_auth import get_authenticated_session, get_region_credentials


def get_salary_backend_session(region: str):
    return get_authenticated_session(region)


def get_salary_region_credentials(region: str) -> tuple[str, str]:
    return get_region_credentials(region)
