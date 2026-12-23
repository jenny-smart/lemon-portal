"""日曆通知（骨架，待實作）。"""

from datetime import datetime
from typing import Optional


def write_event(
    summary: str,
    description: str,
    start: datetime,
    end: datetime,
    calendar_id: Optional[str] = None,
) -> None:
    """寫入排程行事曆事件（待實作）。"""
    raise NotImplementedError("write_event 待實作")
