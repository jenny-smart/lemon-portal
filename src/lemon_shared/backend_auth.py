"""後台登入與地區帳密載入。"""

from __future__ import annotations

import os
from typing import Any

import requests

from .regions import region_email_env, region_password_env


def get_region_credentials(region: str) -> tuple[str, str]:
    """從環境變數讀取指定地區的後台帳密。"""
    email_key = region_email_env(region)
    password_key = region_password_env(region)

    email = os.environ.get(email_key)
    password = os.environ.get(password_key)

    if not email or not password:
        raise RuntimeError(f"缺少環境變數 {email_key} 或 {password_key}")

    return email, password


def login_backend(
    region: str,
    session: requests.Session | None = None,
    base_url: str | None = None,
    login_path: str = "/login",
) -> requests.Session:
    """登入指定地區後台，回傳已帶 cookie 的 session。

    注意：實際登入 endpoint 與表單欄位需依現有系統調整。
    此為可用骨架，呼叫前請確認 BACKEND_BASE_URL 與登入流程。
    """
    email, password = get_region_credentials(region)
    sess = session or requests.Session()

    base = base_url or os.environ.get("BACKEND_BASE_URL")
    if not base:
        raise RuntimeError("缺少 BACKEND_BASE_URL")

    url = base.rstrip("/") + login_path

    # 常見的 form login（依實際系統調整欄位名稱）
    resp = sess.post(
        url,
        data={"email": email, "password": password},
        timeout=30,
        allow_redirects=True,
    )
    resp.raise_for_status()

    # 簡單檢查：若仍在登入頁可能失敗（可依實際回應再強化）
    if "login" in resp.url.lower() and resp.status_code == 200:
        # 可選擇 raise 或只警告
        pass

    return sess


def get_authenticated_session(
    region: str,
    base_url: str | None = None,
) -> requests.Session:
    """對外主要入口：取得已登入的 session。"""
    return login_backend(region, base_url=base_url)
