"""salary_create_period 骨架（lemon-portal 版本）。

原邏輯在 salary-system。此版本使用 lemon-portal 的 Log 與日曆。
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.salary.modules.execution_log_tools import log_salary_execution
from apps.salary.modules.calendar_tools import write_salary_schedule_result

TOOL_NAME = "salary_create_period"
TZ = ZoneInfo("Asia/Taipei")


def run() -> int:
    try:
        message = f"salary_create_period 執行完成（骨架） {datetime.now(TZ).strftime('%Y-%m-%d %H:%M')}"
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
