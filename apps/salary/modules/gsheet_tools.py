"""Sheets 相關工具（salary 系統，lemon-portal 版本）。"""

from __future__ import annotations

import os

import gspread
import pandas as pd

from lemon_shared.gsheet import build_client


def get_service_account_json() -> str | dict:
    raw = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "").strip()
    if not raw:
        raise RuntimeError("缺少 GOOGLE_SERVICE_ACCOUNT_JSON")
    return raw


def build_salary_gsheet_client() -> gspread.Client:
    return build_client(get_service_account_json())


def load_worksheet_as_df(spreadsheet_id: str, sheet_name: str) -> tuple[gspread.Worksheet, pd.DataFrame]:
    client = build_salary_gsheet_client()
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
