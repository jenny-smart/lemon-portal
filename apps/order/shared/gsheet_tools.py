"""Sheets 相關工具（lemon-portal 版本）。

優先使用 lemon_shared.gsheet.build_client。
"""

from __future__ import annotations

import os
from typing import Any

import gspread
import pandas as pd

from lemon_shared.gsheet import build_client


def get_service_account_json() -> str | dict:
    """從環境變數取得服務帳號 JSON。"""
    raw = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
    if not raw:
        raise RuntimeError("缺少 GOOGLE_SERVICE_ACCOUNT_JSON")
    return raw


def build_order_gsheet_client() -> gspread.Client:
    """建立帶配額節流的 client。"""
    return build_client(get_service_account_json())


def load_worksheet_as_df(spreadsheet_id: str, sheet_name: str) -> tuple[gspread.Worksheet, pd.DataFrame]:
    """讀取工作表為 DataFrame，並加上 __sheet_row__ 欄。"""
    client = build_order_gsheet_client()
    sh = client.open_by_key(spreadsheet_id)
    ws = sh.worksheet(sheet_name)

    values = ws.get_all_values()
    if not values:
        raise RuntimeError(f"工作表 {sheet_name} 沒有資料")

    headers = values[0]
    rows = values[1:]
    df = pd.DataFrame(rows, columns=headers)
    if df.columns.duplicated().any():
        df = df.loc[:, ~df.columns.duplicated(keep="first")].copy()
    df["__sheet_row__"] = range(2, len(df) + 2)
    return ws, df
