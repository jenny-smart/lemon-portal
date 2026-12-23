"""後台環境網址計算（lemon-portal 版本）。

原邏輯在 order-system/shared/env_config.py。
此版本從環境變數讀取 BASE_URL。
"""

from __future__ import annotations

import os


ENV_KEYS = (
    "BASE_URL", "ORDER_PREFIX", "LOGIN_URL", "BOOKING_URL", "PURCHASE_URL",
    "GET_MEMBER_URL", "CHECK_CONTAIN_URL", "CALCULATE_HOUR_URL",
    "GET_SECTION_URL", "MAIL_SUCCESS_URL",
)


def compute_env_urls(env_name: str = "prod") -> dict[str, str]:
    """回傳給定 env_name 對應的完整網址組合。"""
    if env_name == "dev":
        base_url = os.environ.get("BASE_URL_DEV", "").rstrip("/")
        order_prefix = os.environ.get("ORDER_PREFIX_DEV", "")
    else:
        base_url = os.environ.get("BASE_URL_PROD", os.environ.get("BACKEND_BASE_URL", "")).rstrip("/")
        order_prefix = os.environ.get("ORDER_PREFIX_PROD", "")

    if not base_url:
        raise RuntimeError("缺少 BASE_URL_PROD / BASE_URL_DEV 或 BACKEND_BASE_URL")

    return {
        "BASE_URL": base_url,
        "ORDER_PREFIX": order_prefix,
        "LOGIN_URL": f"{base_url}/login",
        "BOOKING_URL": f"{base_url}/booking/stored_value_routine",
        "PURCHASE_URL": f"{base_url}/purchase",
        "GET_MEMBER_URL": f"{base_url}/ajax/get_member",
        "CHECK_CONTAIN_URL": f"{base_url}/ajax/check_contain",
        "CALCULATE_HOUR_URL": f"{base_url}/ajax/calculate_hour",
        "GET_SECTION_URL": f"{base_url}/ajax/get_section",
        "MAIL_SUCCESS_URL": f"{base_url}/purchase/mail_success/{{order_no}}",
    }


def compute_env_url_tuple(env_name: str = "prod") -> tuple:
    urls = compute_env_urls(env_name)
    return tuple(urls[k] for k in ENV_KEYS)
