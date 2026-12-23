"""日曆通知（salary 系統，lemon-portal 版本）。"""

from __future__ import annotations

from lemon_shared.calendar import write_event, write_schedule_result


def write_salary_schedule_result(function_name: str, success: bool, detail: str) -> str:
    return write_schedule_result(function_name=function_name, success=success, detail=detail)


def write_salary_calendar_event(summary: str, description: str, start, end=None, calendar_id=None) -> str:
    return write_event(summary=summary, description=description, start=start, end=end, calendar_id=calendar_id)
