"""環境設定（lemon-portal 版本）。

從 order-system/env.py 搬入並簡化。
帳密與 API Key 由環境變數或 Streamlit Secrets 讀取。
"""

from __future__ import annotations

import os

try:
    import streamlit as st
except Exception:
    st = None


def _secret(name: str, default: str = "") -> str:
    value = os.getenv(name)
    if value is not None and str(value).strip():
        return str(value).strip()
    if st is not None:
        try:
            value = st.secrets.get(name, "")
            if value is not None and str(value).strip():
                return str(value).strip()
        except Exception:
            pass
    return default


ENV = _secret("ENV", "prod")
BASE_URL_DEV = _secret("BASE_URL_DEV", "https://backend-dev.lemonclean.com.tw")
BASE_URL_PROD = _secret("BASE_URL_PROD", "https://backend.lemonclean.com.tw")
ORDER_PREFIX_DEV = _secret("ORDER_PREFIX_DEV", "TT")
ORDER_PREFIX_PROD = _secret("ORDER_PREFIX_PROD", "LC")

ORDER_OPERATIONS_SPREADSHEET_ID = _secret(
    "ORDER_OPERATIONS_SPREADSHEET_ID", "1fj0P232u0A9EGnGdy620TsyfqM2S86EEpGfpyP7Ya90"
)
GOOGLE_SHEET_ID = _secret("GOOGLE_SHEET_ID", "1de41gNvBZCGdfy0qNouRNEaQD7R019VAvz2cfq88ZrE")

ENABLE_GCAL_COLOR_SYNC = True
REQUEST_DELAY = 1

GOOGLE_CALENDAR_MAP = {
    "台北": "lemonclean925@gmail.com",
    "台中": "lemonclean.com.tw_8soa7prkegf34tjp5b3okl6rqs@group.calendar.google.com",
}

COLOR_PURPLE = "3"
COLOR_YELLOW = "5"
COLOR_RESERVE = "7"


def base_url(env: str | None = None) -> str:
    e = env or ENV
    return BASE_URL_DEV if e == "dev" else BASE_URL_PROD


def order_prefix(env: str | None = None) -> str:
    e = env or ENV
    return ORDER_PREFIX_DEV if e == "dev" else ORDER_PREFIX_PROD
