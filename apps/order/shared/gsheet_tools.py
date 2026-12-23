"""Google Sheets 讀寫輔助（lemon-portal 版本）。

使用 lemon_shared.gsheet 的 client，避免重複憑證邏輯。
"""

from __future__ import annotations

import pandas as pd
import gspread

from lemon_shared.gsheet import build_client
from apps.order.shared.env_config import GOOGLE_SHEET_ID


HEADER_ALIASES = {
    "沒班表日期": "沒班表日",
    "餘額不足未送": "餘額不足",
    "日曆改色原因": "日曆改色內容",
}


def load_worksheet(sheet_name: str, spreadsheet_id: str | None = None) -> tuple[gspread.Worksheet, pd.DataFrame]:
    """讀取工作表為 DataFrame，並加上 __sheet_row__。"""
    client = build_client()
    sh = client.open_by_key(spreadsheet_id or GOOGLE_SHEET_ID)
    ws = sh.worksheet(sheet_name)

    values = ws.get_all_values()
    if not values:
        raise Exception(f"工作表 {sheet_name} 沒有資料")

    headers = values[0]
    rows = values[1:]
    df = pd.DataFrame(rows, columns=headers)
    if df.columns.duplicated().any():
        df = df.loc[:, ~df.columns.duplicated(keep="first")].copy()
    df["__sheet_row__"] = range(2, len(df) + 2)

    for name, short in HEADER_ALIASES.items():
        if name not in df.columns and short in df.columns:
            df[name] = df[short]

    return ws, df


def ensure_columns(ws: gspread.Worksheet, required: list[str]) -> list[str]:
    """確保工作表有指定欄位，缺少則補上。"""
    headers = ws.row_values(1)
    changed = False
    for col in required:
        if col not in headers and HEADER_ALIASES.get(col) not in headers:
            headers.append(col)
            changed = True
    if changed:
        ws.resize(rows=max(ws.row_count, 1), cols=len(headers))
        ws.update("A1", [headers])
    return headers
