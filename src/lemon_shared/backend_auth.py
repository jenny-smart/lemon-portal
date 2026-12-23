"""後台登入與地區帳密載入（骨架，待實作）。"""

import os
from typing import Tuple

import requests

from .regions import region_email_env, region_password_env


def get_region_credentials(region: str) -> Tuple[str, str]:
    """從環境變數讀取指定地區的後台帳密。"""
    email = os.environ.get(region_email_env(region))
    password = os.environ.get(region_password_env(region))
    if not email or not password:
        raise RuntimeError(f"缺少 {region} 的帳密環境變數")
    return email, password


def login_backend(region: str) -> requests.Session:
    """回傳已登入後台的 requests.Session（待實作）。"""
    raise NotImplementedError("login_backend 待實作")
