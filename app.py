"""lemon-portal 統一 Streamlit 入口。

可執行已搬入的排程骨架，並查看核心工具狀態。
真實業務邏輯仍持續搬入中。
"""

from __future__ import annotations

import sys
from pathlib import Path

# 讓 apps.* 與 lemon_shared 可被匯入（不依賴 editable install）
ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
for p in (str(ROOT), str(SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

import streamlit as st

st.set_page_config(page_title="Lemon Portal", layout="wide")
st.title("Lemon Portal")
st.caption("三系統整併入口（骨架可執行，完整業務邏輯持續搬入中）")

tab_order, tab_tool, tab_salary, tab_status = st.tabs(["Order", "Tool", "Salary", "狀態"])

with tab_order:
    st.subheader("Order 排程")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("ATM 未付款檢查"):
            from apps.order.schedules.atm_unpaid_schedule import run
            code = run(dry_run=True)
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("檸檬人待換專員"):
            from apps.order.schedules.lemon_ren_clear_schedule import run
            code = run(dry_run=True)
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
    with col2:
        if st.button("金額期間檢查"):
            from apps.order.schedules.price_period_check_schedule import run
            code = run(dry_run=True)
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("客人備註查詢"):
            from apps.order.schedules.customer_memo_schedule import run
            code = run(dry_run=True)
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")

with tab_tool:
    st.subheader("Tool 排程")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cloud Schedule Router"):
            from apps.tool.schedules.cloud_schedule import run
            code = run(dry_run=True)
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("每日摘要"):
            from apps.tool.schedules.daily_digest import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
    with col2:
        if st.button("財務排程"):
            from apps.tool.schedules.finance_schedule import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("每月排程"):
            from apps.tool.schedules.monthly_schedule import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")

with tab_salary:
    st.subheader("Salary 排程")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("建立期別"):
            from apps.salary.schedules.salary_create_period import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("即時估薪"):
            from apps.salary.schedules.live_estimate import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
    with col2:
        if st.button("金流對帳"):
            from apps.salary.schedules.payment_reconciliation import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")
        if st.button("清潔承攬"):
            from apps.salary.schedules.cleaning_contract import run
            code = run()
            st.success(f"完成（exit {code}）") if code == 0 else st.error(f"失敗（exit {code}）")

with tab_status:
    st.subheader("目前狀態")
    st.markdown("""
| 層級 | 狀態 |
|------|------|
| `lemon_shared`（Sheets / Log / 日曆 / 帳密） | ✅ 可用 |
| 三系統核心工具 | ✅ 可用 |
| 排程骨架 | ⚠️ 可執行（業務邏輯佔位） |
| 完整業務邏輯 | 🔄 持續搬入中 |
| 統一入口 | ✅ 本頁 |
    """)
    st.info("點選上方按鈕可執行對應骨架（dry-run 或實際寫 Log／日曆）。完整查詢後台、貼表、計算等邏輯仍待逐步補齊。")
