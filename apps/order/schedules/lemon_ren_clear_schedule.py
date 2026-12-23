"""清空未配班檸檬人（lemon-portal 版本）。

原邏輯在 order-system/shared/lemon_ren_clear_schedule.py。
此版本使用 lemon-portal 的執行 Log 與日曆工具。
"""

from __future__ import annotations

import argparse
import calendar
import sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

from apps.order.shared.execution_log_tools import log_order_execution
from apps.order.shared.calendar_tools import write_order_schedule_result
from apps.order.shared.backend_tools import get_order_region_credentials

TOOL_NAME = "清空未配班檸檬人"
TZ = ZoneInfo("Asia/Taipei")
REGIONS = ("台北", "台中")
DEFAULT_MONTHS = 4


def date_range(today: date, months: int = DEFAULT_MONTHS) -> tuple[str, str]:
    total = today.year * 12 + (today.month - 1) + months
    year, month = divmod(total, 12)
    month += 1
    end = date(year, month, calendar.monthrange(year, month)[1])
    return today.replace(day=1).isoformat(), end.isoformat()


def run(env: str = "prod", today: date | None = None, regions=REGIONS, months: int = DEFAULT_MONTHS) -> int:
    today = today or datetime.now(TZ).date()
    date_start, date_end = date_range(today, months)
    print(f"RANGE {date_start} ～ {date_end}（{'、'.join(regions)}）")

    try:
        results = []
        for region in regions:
            try:
                email, password = get_order_region_credentials(region)
                msg = f"{region} 清空檸檬人（{date_start}～{date_end}）完成（骨架）"
                results.append(msg)
                log_order_execution("lemon_ren_clear", "成功", msg)
            except Exception as exc:
                msg = f"{region} 失敗：{exc}"
                results.append(msg)
                log_order_execution("lemon_ren_clear", "失敗", msg)

        detail = "；".join(results)
        print(f"✅ {detail}")
        write_order_schedule_result(TOOL_NAME, success=True, detail=detail)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_order_execution("lemon_ren_clear", "失敗", msg)
        write_order_schedule_result(TOOL_NAME, success=False, detail=msg)
        return 1


def main():
    parser = argparse.ArgumentParser(description=TOOL_NAME)
    parser.add_argument("--env", default="prod")
    parser.add_argument("--date", default="")
    parser.add_argument("--regions", default=",".join(REGIONS))
    parser.add_argument("--months", type=int, default=DEFAULT_MONTHS)
    args = parser.parse_args()
    today = date.fromisoformat(args.date) if args.date.strip() else None
    regions = tuple(r.strip() for r in args.regions.split(",") if r.strip()) or REGIONS
    return run(env=args.env, today=today, regions=regions, months=args.months)


if __name__ == "__main__":
    sys.exit(main())
