"""salary 系統金流對帳排程骨架。"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.salary.modules.execution_log_tools import log_salary_execution
from apps.salary.modules.calendar_tools import write_salary_schedule_result
from apps.salary.modules.period_utils import get_auto_period

TOOL_NAME = "金流對帳"
TZ = ZoneInfo("Asia/Taipei")


def run() -> int:
    try:
        period = get_auto_period()
        message = f"金流對帳（期別 {period}）執行完成（骨架）"
        print(f"✅ {message}")
        log_salary_execution("payment_reconciliation", "成功", message)
        write_salary_schedule_result(TOOL_NAME, success=True, detail=message)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_salary_execution("payment_reconciliation", "失敗", msg)
        write_salary_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.parse_args()
    return run()


if __name__ == "__main__":
    sys.exit(main())
