"""lemon-portal Tool 分頁：以 tool-system 排程中樞為主。

tool-system 的角色是讀主控表「排程設定」，依功能代號派送到各系統的 workflow。
本分頁讓使用者查看主控表狀態，並手動觸發 Router 或單一功能。
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SRC = ROOT / "src"
for p in (str(ROOT), str(SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

import streamlit as st

CATEGORIES = {
    "日排程": [
        "schedule_report", "staff_schedule", "orders_report", "staff_info",
        "notify", "daily_digest", "performance_report",
    ],
    "外場／服務": [
        "field_all", "field_roster", "field_raise", "service_all",
    ],
    "財務": [
        "fixed_expense", "fixed_expense_mail", "fixed_expense_remit",
        "revenue_reconcile", "deposit_report", "cash_gap_check",
    ],
    "月排程": [
        "half_month_orders_1", "half_month_orders_2", "refund_report",
        "prepaid_report", "stored_value_settlement",
    ],
    "派送到 order-system": [
        "atm_unpaid", "customer_memo_daily", "lemon_ren_clear",
        "price_period_check", "weekend_reminder", "rating_complaint_daily",
    ],
    "派送到 salary-system": [
        "salary_create_period", "salary_live_estimate",
    ],
}


def render():
    st.markdown("##### 排程中樞（tool-system）")
    st.caption("讀主控表「排程設定」→ 依功能代號派送到各系統 workflow")

    with st.container(border=True):
        st.markdown("**主控表狀態**")
        if st.button("讀取排程設定", key="tool_load_schedule"):
            try:
                from apps.tool.shared.gsheet_tools import load_master_schedule
                rows = load_master_schedule()
                if rows:
                    st.success(f"讀到 {len(rows)} 筆排程設定")
                    import pandas as pd
                    df = pd.DataFrame(rows)
                    show_cols = [c for c in ["啟用", "功能代號", "功能名稱", "時間", "頻率", "系統名稱"] if c in df.columns]
                    if show_cols:
                        st.dataframe(df[show_cols].head(20), use_container_width=True, hide_index=True)
                    else:
                        st.dataframe(df.head(20), use_container_width=True, hide_index=True)
                else:
                    st.warning("主控表「排程設定」沒有資料，或工作表不存在")
            except Exception as exc:
                st.error(f"讀取失敗：{exc}")

    st.markdown("---")
    st.markdown("**手動觸發**")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("執行 Cloud Schedule Router（dry-run）", use_container_width=True, type="primary"):
            _run_router(dry_run=True)
        if st.button("每日摘要", use_container_width=True):
            _run_daily_digest()
    with col2:
        if st.button("財務排程（骨架）", use_container_width=True):
            _run_finance()
        if st.button("每月排程（骨架）", use_container_width=True):
            _run_monthly()

    st.markdown("---")
    st.markdown("**功能分類（參考）**")
    for cat, keys in CATEGORIES.items():
        with st.expander(cat):
            st.write("、".join(keys))
            st.caption("實際執行由主控表「排程設定」的時間與啟用欄決定")


def _run_and_show(label: str, func, **kwargs):
    with st.spinner(f"正在執行 {label}…"):
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                code = func(**kwargs)
            output = buf.getvalue().strip()
        except Exception as exc:
            st.error(f"❌ {label} 發生錯誤：{exc}")
            return
    if code == 0:
        st.success(f"✅ {label} 完成")
    else:
        st.error(f"❌ {label} 失敗（exit {code}）")
    if output:
        with st.container(border=True):
            st.markdown("**輸出**")
            st.code(output, language="text")


def _run_router(dry_run: bool = True):
    from apps.tool.schedules.cloud_schedule import run
    _run_and_show("Cloud Schedule Router", run, dry_run=dry_run)


def _run_daily_digest():
    from apps.tool.schedules.daily_digest import run
    _run_and_show("每日摘要", run)


def _run_finance():
    from apps.tool.schedules.finance_schedule import run
    _run_and_show("財務排程", run)


def _run_monthly():
    from apps.tool.schedules.monthly_schedule import run
    _run_and_show("每月排程", run)
