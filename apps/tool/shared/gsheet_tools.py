"""tool 系統 Sheets 工具（lemon-portal 版本）。"""

from __future__ import annotations

import os

import gspread

from lemon_shared.gsheet import build_client


MASTER_SPREADSHEET_ID = os.getenv("MASTER_SPREADSHEET_ID", "1nNAXy6rvBnGR8ACnqKKzKNA4-UwZtZp47i806EPmR_8")


def load_master_schedule() -> list[dict]:
    """讀取主控表「排程設定」分頁。"""
    client = build_client()
    sh = client.open_by_key(MASTER_SPREADSHEET_ID)
    try:
        ws = sh.worksheet("排程設定")
    except gspread.exceptions.WorksheetNotFound:
        return []
    rows = ws.get_all_records()
    return rows
