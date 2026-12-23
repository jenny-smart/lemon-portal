"""tool Cloud Schedule Router（真實查詢主控表版）。"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.tool.shared.execution_log_tools import log_tool_execution
from apps.tool.shared.calendar_tools import write_tool_schedule_result
from apps.tool.shared.gsheet_tools import load_master_schedule

TOOL_NAME = "Cloud Schedule Router"
TZ = ZoneInfo("Asia/Taipei")


def run(timestamp: str | None = None, dry_run: bool = False) -> int:
    now = datetime.now(TZ)
    ts = timestamp or str(int(now.timestamp()))
    try:
        try:
            rows = load_master_schedule()
            count = len(rows)
            message = f"Cloud Schedule Router（{ts}）讀到 {count} 筆排程設定"
        except Exception as e:
            message = f"Cloud Schedule Router（{ts}）讀主控表失敗：{e}"
            log_tool_execution("cloud_schedule", "失敗", message)
            write_tool_schedule_result(TOOL_NAME, success=False, detail=message)
            return 1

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
