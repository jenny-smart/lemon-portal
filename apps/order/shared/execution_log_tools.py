"""執行 Log（lemon-portal 版本）。

使用 lemon_shared.execution_log.log_execution。
"""

from __future__ import annotations

import os

from lemon_shared.execution_log import log_execution as _shared_log


def log_order_execution(
    function_code: str,
    status: str,
    message: str,
    spreadsheet_id: str | None = None,
    sheet_name: str | None = None,
) -> None:
    """寫入 order 系統的執行 Log。"""
    sid = spreadsheet_id or os.environ.get("MASTER_SHEET_ID") or os.environ.get("GOOGLE_SHEET_ID")
    if not sid:
        raise RuntimeError("缺少主控表 ID（MASTER_SHEET_ID 或 GOOGLE_SHEET_ID）")

    _shared_log(
        system="order",
        function_code=function_code,
        status=status,
        message=message,
        spreadsheet_id=sid,
        sheet_name=sheet_name,
    )
