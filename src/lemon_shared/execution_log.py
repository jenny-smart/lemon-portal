"""主控表執行 Log（骨架，待實作）。"""

from typing import Optional


def log_execution(
    system: str,
    function_code: str,
    status: str,
    message: str,
    spreadsheet_id: str,
    sheet_name: Optional[str] = None,
) -> None:
    """append 執行紀錄到主控表（待實作）。"""
    raise NotImplementedError("log_execution 待實作")
