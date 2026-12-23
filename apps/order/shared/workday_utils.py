"""工作日判斷輔助（lemon-portal 簡易版）。

完整版可讀 config/taiwan_work_calendar.json，此處提供基本週六日判斷。
"""

from __future__ import annotations

from datetime import date


def is_weekend(d: date) -> bool:
    return d.weekday() >= 5


def is_workday_simple(d: date) -> bool:
    """簡易：週一至週五視為上班日（不含國定假日／補班）。"""
    return not is_weekend(d)
