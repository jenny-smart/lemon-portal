"""客人備註非空白排程（lemon-portal 版本）。

原邏輯在 order-system/shared/customer_memo_schedule.py。
此版本使用 lemon-portal 的 Log、日曆與地區帳密。
"""

from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from apps.order.shared.execution_log_tools import log_order_execution
from apps.order.shared.calendar_tools import write_order_schedule_result
from apps.order.shared.accounts_tools import get_account

TOOL_NAME = "客人備註非空白"
TZ = ZoneInfo("Asia/Taipei")
RUN_AT = time(8, 0)
REGIONS = ("台北", "台中")


def previous_workday(day: date) -> date:
    """簡易前一上班日（週一回週五；完整工作日曆待補）。"""
    prev = day - timedelta(days=1)
    while prev.weekday() >= 5:
        prev -= timedelta(days=1)
    return prev


def query_window(today: date) -> tuple[datetime, datetime]:
    """前一上班日 08:00 ～ 今天 08:00。"""
    start_day = previous_workday(today)
    return datetime.combine(start_day, RUN_AT), datetime.combine(today, RUN_AT)


def run(env: str = "prod", today: date | None = None, regions=REGIONS, dry_run: bool = False) -> int:
    today = today or datetime.now(TZ).date()
    if today.weekday() >= 5:
        msg = f"{today} 非上班日，略過"
        print(msg)
        log_order_execution("customer_memo_daily", "略過", msg)
        return 0

    window = query_window(today)
    print(f"RANGE {window[0]:%Y-%m-%d %H:%M} ～ {window[1]:%Y-%m-%d %H:%M}")

    try:
        results = []
        for region in regions:
            try:
                account = get_account(region)
                if not account.get("email") or not account.get("password"):
                    results.append(f"{region}：略過（未設定帳密）")
                    continue
                msg = f"{region} 客人備註查詢完成（骨架）"
                results.append(msg)
                log_order_execution("customer_memo_daily", "成功", msg)
            except Exception as exc:
                msg = f"{region} 失敗：{exc}"
                results.append(msg)
                log_order_execution("customer_memo_daily", "失敗", msg)

        detail = "；".join(results)
        print(f"✅ {detail}")
        if not dry_run:
            write_order_schedule_result(TOOL_NAME, success=True, detail=detail)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_order_execution("customer_memo_daily", "失敗", msg)
        write_order_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.add_argument("--env", default="prod")
    parser.add_argument("--date", default="")
    parser.add_argument("--regions", default=",".join(REGIONS))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    today = date.fromisoformat(args.date) if args.date.strip() else None
    regions = tuple(r.strip() for r in args.regions.split(",") if r.strip()) or REGIONS
    return run(env=args.env, today=today, regions=regions, dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
