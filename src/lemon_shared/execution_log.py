"""主控表執行 Log。"""

from __future__ import annotations

import os
from datetime import datetime
from typing import Any

import gspread

from .gsheet import build_client


def log_execution(
    system: str,
    function_code: str,
    status: str,
    message: str,
    spreadsheet_id: str,
    sheet_name: str | None = None,
    service_account_json: str | dict | None = None,
) -> None:
    """append 一筆執行紀錄到主控表。

    Args:
        system: "order" / "tool" / "salary" 等。
        function_code: 主控表功能代號。
        status: "成功" / "失敗" / "略過"。
        message: 詳細訊息。
        spreadsheet_id: 主控表 ID。
        sheet_name: 分頁名稱，預設為「{年} 執行 Log」。
        service_account_json: 服務帳號 JSON，預設讀環境變數 GOOGLE_SERVICE_ACCOUNT_JSON。
    """
    sa_json = service_account_json or os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON")
    if not sa_json:
        raise RuntimeError("缺少 GOOGLE_SERVICE_ACCOUNT_JSON")

    client = build_client(sa_json)
    spreadsheet = client.open_by_key(spreadsheet_id)

    if sheet_name is None:
        sheet_name = f"{datetime.now().year} 執行 Log"

    try:
        ws = spreadsheet.worksheet(sheet_name)
    except gspread.WorksheetNotFound:
        ws = spreadsheet.add_worksheet(title=sheet_name, rows=2000, cols=8)
        # 寫入標題列
        ws.append_row(
            ["時間", "系統", "功能代號", "狀態", "訊息"],
            value_input_option="USER_ENTERED",
        )

    row = [
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        system,
        function_code,
        status,
        message,
    ]
    ws.append_row(row, value_input_option="USER_ENTERED")
