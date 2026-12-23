"""日曆通知（lemon-portal 版本）。

使用 lemon_shared.calendar。
"""

from __future__ import annotations

from lemon_shared.calendar import write_event, write_schedule_result


def write_order_schedule_result(function_name: str, success: bool, detail: str) -> str:
    """寫入 order 排程結果到日曆。"""
    return write_schedule_result(function_name=function_name, success=success, detail=detail)


def write_order_calendar_event(summary: str, description: str, start, end=None, calendar_id=None) -> str:
    """寫入一般日曆事件。"""
    return write_event(summary=summary, description=description, start=start, end=end, calendar_id=calendar_id)
