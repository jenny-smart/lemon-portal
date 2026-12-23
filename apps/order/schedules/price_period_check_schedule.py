"""金額期間檢查排程（真實查詢版）。"""

from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from apps.order.shared.execution_log_tools import log_order_execution
from apps.order.shared.calendar_tools import write_order_schedule_result
from apps.order.shared.accounts_tools import get_account
from apps.order.shared.backend_client import BackendClient

TOOL_NAME = "金額期間檢查"
TZ = ZoneInfo("Asia/Taipei")
REGIONS = ("台北", "台中")
CUTOFF = time(17, 0)


def query_window(today: date) -> tuple[datetime, datetime]:
    end = datetime.combine(today, CUTOFF)
    return end - timedelta(days=1), end


def run(env: str = "prod", today: date | None = None, regions=REGIONS, dry_run: bool = False) -> int:
    today = today or datetime.now(TZ).date()
    window = query_window(today)
    print(f"RANGE {window[0]:%Y-%m-%d %H:%M} ～ {window[1]:%Y-%m-%d %H:%M}")

    results = []
    try:
        for region in regions:
            try:
                account = get_account(region)
                if not account.get("email") or not account.get("password"):
                    results.append(f"{region}：略過（未設定帳密）")
                    continue
                with BackendClient(region, env) as client:
                    orders = client.search_orders({
                        "date_s": window[0].strftime("%Y-%m-%d"),
                        "date_e": window[1].strftime("%Y-%m-%d"),
                    })
                count = len(orders)
                msg = f"{region} 區間內 {count} 筆訂單"
                results.append(msg)
                log_order_execution("price_period_check", "成功", msg)
            except Exception as exc:
                msg = f"{region} 失敗：{exc}"
                results.append(msg)
                log_order_execution("price_period_check", "失敗", msg)

        detail = "；".join(results)
        print(f"✅ {detail}")
        if not dry_run:
            write_order_schedule_result(TOOL_NAME, success=True, detail=detail)
        return 0
    except Exception as exc:
        msg = str(exc)
        print(f"❌ {TOOL_NAME}失敗：{msg}")
        log_order_execution("price_period_check", "失敗", msg)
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
