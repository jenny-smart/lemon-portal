"""tool 系統財務排程骨架（固定費用、現金缺口等）。"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.tool.shared.execution_log_tools import log_tool_execution
from apps.tool.shared.calendar_tools import write_tool_schedule_result

TOOL_NAME = "財務排程"
TZ = ZoneInfo("Asia/Taipei")


def run() -> int:
    try:
        message = f"財務排程執行完成（骨架） {datetime.now(TZ).strftime('%Y-%m-%d')}"
        print(f"✅ {message}")
        log_tool_execution("finance_schedule", "成功", message)
        write_tool_schedule_result(TOOL_NAME, success=True, detail=message)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_tool_execution("finance_schedule", "失敗", msg)
        write_tool_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.parse_args()
    return run()


if __name__ == "__main__":
    sys.exit(main())
