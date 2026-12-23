"""地區帳號輔助（lemon-portal 版本）。

從環境變數讀取，與 lemon_shared.regions 對齊。
"""

from __future__ import annotations

import os

from lemon_shared.regions import REGION_ENV_PREFIX, REGIONS


def get_accounts() -> dict[str, dict]:
    """回傳各地區帳號資訊（email / password 從環境變數讀）。"""
    result = {}
    for region in REGIONS:
        prefix = REGION_ENV_PREFIX[region]
        result[region] = {
            "email": os.environ.get(f"{prefix}_EMAIL", "").strip(),
            "password": os.environ.get(f"{prefix}_PASSWORD", "").strip(),
        }
    return result


def get_account(region: str) -> dict:
    accounts = get_accounts()
    if region not in accounts:
        raise ValueError(f"未知地區: {region}")
    return accounts[region]
