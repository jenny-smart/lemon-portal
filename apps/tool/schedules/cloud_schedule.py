"""tool 系統 Cloud Schedule Router 骨架（lemon-portal 版本）。

原邏輯在 tool-system 的 scripts/cloud_schedule.py。
此版本使用 lemon-portal 的 Log 與日曆。
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.tool.shared.execution_log_tools import log_tool_execution
from apps.tool.shared.calendar_tools import write_tool_schedule_result

TOOL_NAME = "Cloud Schedule Router"
TZ = ZoneInfo("Asia/Taipei")


def run(timestamp: str | None = None, dry_run: bool = False) -> int:
    """讀取主控表排程設定並派送（骨架）。"""
    now = datetime.now(TZ)
    ts = timestamp or str(int(now.timestamp()))
    try:
        message = f"Cloud Schedule Router 執行（{ts}）完成（骨架）{' dry-run' if dry_run else ''}"
        print(f"✅ {message}")
        log_tool_execution("cloud_schedule", "成功", message)
        if not dry_run:
            write_tool_schedule_result(TOOL_NAME, success=True, detail=message)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_tool_execution("cloud_schedule", "失敗", msg)
        write_tool_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.add_argument("--timestamp", default="")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    return run(timestamp=args.timestamp.strip() or None, dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
