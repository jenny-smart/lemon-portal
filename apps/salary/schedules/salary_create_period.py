"""salary 建立期別（真實期別判斷版）。"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.salary.modules.execution_log_tools import log_salary_execution
from apps.salary.modules.calendar_tools import write_salary_schedule_result
from apps.salary.modules.period_utils import get_auto_period, get_period_display

TOOL_NAME = "建立期別"
TZ = ZoneInfo("Asia/Taipei")


def run() -> int:
    try:
        period = get_auto_period()
        display = get_period_display(period)
        message = f"建立期別：目前期別 {period}（{display}）"
        print(f"✅ {message}")
        log_salary_execution("salary_create_period", "成功", message)
        write_salary_schedule_result(TOOL_NAME, success=True, detail=message)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_salary_execution("salary_create_period", "失敗", msg)
        write_salary_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.parse_args()
    return run()


if __name__ == "__main__":
    sys.exit(main())
