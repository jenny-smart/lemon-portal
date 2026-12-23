"""lemon-portal 統一 Streamlit 入口。

可設定條件後執行排程，並以清楚的方式顯示結果。
"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
for p in (str(ROOT), str(SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

import streamlit as st

st.set_page_config(page_title="Lemon Portal", layout="wide", page_icon="🍋")

st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; }
    div[data-testid="stExpander"] { border: 1px solid #e0e0e0; border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

st.title("🍋 Lemon Portal")
st.caption("Order · Tool · Salary 整併入口")

tab_order, tab_tool, tab_salary, tab_status = st.tabs(["📦 Order", "🔧 Tool", "💰 Salary", "ℹ️ 狀態"])


def run_and_show(label: str, func, *args, **kwargs):
    """執行函式並以卡片方式顯示結果。"""
    with st.spinner(f"正在執行 {label}…"):
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                code = func(*args, **kwargs)
            output = buf.getvalue().strip()
        except Exception as exc:
            st.error(f"❌ {label} 發生錯誤")
            st.exception(exc)
            if buf.getvalue():
                with st.expander("詳細輸出"):
                    st.code(buf.getvalue(), language="text")
            return 1

    if code == 0:
        st.success(f"✅ {label} 完成")
    else:
        st.error(f"❌ {label} 失敗（exit {code}）")

    if output:
        with st.container(border=True):
            st.markdown("**執行結果**")
            for line in output.splitlines():
                if line.startswith("✅"):
                    st.success(line)
                elif line.startswith("❌"):
                    st.error(line)
                elif line.startswith("RANGE") or line.startswith("WARN"):
                    st.info(line)
                else:
                    st.write(line)
    else:
        st.info("沒有輸出訊息")
    return code


# ==================== Order ====================
with tab_order:
    st.subheader("📦 Order 排程")

    with st.container(border=True):
        st.markdown("##### 查詢條件")
        c1, c2, c3 = st.columns(3)
        env = c1.selectbox("環境", ["prod", "dev"], index=0, key="order_env")
        regions = c2.multiselect("地區", ["台北", "台中"], default=["台北", "台中"], key="order_regions")
        dry_run = c3.checkbox("只查詢不寫日曆", value=True, key="order_dry")

        d1, d2 = st.columns(2)
        today = date.today()
        date_from = d1.date_input("開始日期", value=today - timedelta(days=1), key="order_from")
        date_to = d2.date_input("結束日期", value=today, key="order_to")

    st.markdown("##### 執行")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("ATM 未付款檢查", use_container_width=True, type="primary"):
            from apps.order.schedules.atm_unpaid_schedule import run
            run_and_show("ATM 未付款檢查", run, env=env, regions=tuple(regions), dry_run=dry_run)

        if st.button("檸檬人待換專員", use_container_width=True):
            from apps.order.schedules.lemon_ren_clear_schedule import run
            run_and_show("檸檬人待換專員", run, env=env, regions=tuple(regions), dry_run=dry_run)

    with col2:
        if st.button("金額期間檢查", use_container_width=True):
            from apps.order.schedules.price_period_check_schedule import run
            run_and_show("金額期間檢查", run, env=env, today=date_to, regions=tuple(regions), dry_run=dry_run)

        if st.button("客人備註查詢", use_container_width=True):
            from apps.order.schedules.customer_memo_schedule import run
            run_and_show("客人備註查詢", run, env=env, today=date_to, regions=tuple(regions), dry_run=dry_run)

# ==================== Tool ====================
with tab_tool:
    st.subheader("🔧 Tool 排程")

    with st.container(border=True):
        st.markdown("##### 查詢條件")
        tool_dry = st.checkbox("只查詢不寫日曆", value=True, key="tool_dry")

    st.markdown("##### 執行")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cloud Schedule Router", use_container_width=True, type="primary"):
            from apps.tool.schedules.cloud_schedule import run
            run_and_show("Cloud Schedule Router", run, dry_run=tool_dry)

        if st.button("每日摘要", use_container_width=True):
            from apps.tool.schedules.daily_digest import run
            run_and_show("每日摘要", run)

    with col2:
        if st.button("財務排程", use_container_width=True):
            from apps.tool.schedules.finance_schedule import run
            run_and_show("財務排程", run)

        if st.button("每月排程", use_container_width=True):
            from apps.tool.schedules.monthly_schedule import run
            run_and_show("每月排程", run)

# ==================== Salary ====================
with tab_salary:
    st.subheader("💰 Salary 排程")

    st.markdown("##### 執行")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("建立期別", use_container_width=True, type="primary"):
            from apps.salary.schedules.salary_create_period import run
            run_and_show("建立期別", run)

        if st.button("即時估薪", use_container_width=True):
            from apps.salary.schedules.live_estimate import run
            run_and_show("即時估薪", run)

    with col2:
        if st.button("金流對帳", use_container_width=True):
            from apps.salary.schedules.payment_reconciliation import run
            run_and_show("金流對帳", run)

        if st.button("清潔承攬", use_container_width=True):
            from apps.salary.schedules.cleaning_contract import run
            run_and_show("清潔承攬", run)

# ==================== 狀態 ====================
with tab_status:
    st.subheader("ℹ️ 目前狀態")

    c1, c2, c3 = st.columns(3)
    c1.metric("共用模組", "可用", help="Sheets / Log / 日曆 / 帳密")
    c2.metric("排程可執行", "是", help="可設定條件並顯示結果")
    c3.metric("完整業務邏輯", "搬入中", help="明細解析、貼表、計算")

    st.markdown("---")
    st.markdown("""
    **使用方式**
    1. 選擇分頁（Order / Tool / Salary）
    2. 設定查詢條件（地區、日期、是否只查詢）
    3. 點選按鈕執行
    4. 結果會顯示在按鈕下方（各區筆數、成功／失敗）
    """)
    st.info("完整明細與貼表邏輯仍持續搬入中。目前可確認各區查詢是否成功與筆數。")
