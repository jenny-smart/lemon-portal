"""ATM 待付款清單同步（lemon-portal 版本）。

原邏輯在 order-system/shared/atm_unpaid_schedule.py。
此版本使用 lemon-portal 的執行 Log 與日曆工具。
業務查詢與貼上邏輯待後續從原系統完整搬入。
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

from apps.order.shared.execution_log_tools import log_order_execution
from apps.order.shared.calendar_tools import write_order_schedule_result

TOOL_NAME = "ATM 待付款同步"
TZ = ZoneInfo("Asia/Taipei")


def run(env: str = "prod", today: str | None = None) -> int:
    """執行 ATM 待付款同步。

    TODO: 搬入原 memo_system.atm.run_scheduled_unpaid_sync 邏輯。
    """
    today = today or datetime.now(TZ).date().isoformat()
    try:
        message = f"ATM 待付款同步（{today}）完成（骨架）"
        print(f"✅ {message}")
        log_order_execution("atm_unpaid", "成功", message)
        write_order_schedule_result(TOOL_NAME, success=True, detail=message)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_order_execution("atm_unpaid", "失敗", msg)
        write_order_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.add_argument("--env", default="prod", choices=["prod", "dev"])
    parser.add_argument("--date", default="", help="YYYY-MM-DD，空白＝今天")
    args = parser.parse_args(argv)
    return run(args.env, args.date.strip() or None)


if __name__ == "__main__":
    sys.exit(main())
