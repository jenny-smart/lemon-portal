"""lemon-portal：以 tool-system 排程控制台為主的操作介面。"""

from __future__ import annotations

import io
import sys
from contextlib import redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
for p in (str(ROOT), str(SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

import streamlit as st

st.set_page_config(page_title="Lemon Portal", page_icon="🍋", layout="wide")

TZ = timezone(timedelta(hours=8))

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&display=swap');
html, body, [class*="css"] { font-family: 'Noto Sans TC', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stAppViewContainer"] { background: #f4f6f9; }
.block-container { padding: 0 1.5rem 2rem !important; max-width: 1200px !important; }

.topbar {
    background: #fff; margin: 0 -1.5rem; padding: 0 24px;
    border-bottom: 1px solid #e8ecf0;
    box-shadow: 0 1px 6px rgba(15,23,42,.05);
}
.topbar-inner { display: flex; align-items: center; height: 56px; }
.topbar-logo { font-size: 24px; }
.topbar-name { font-size: 18px; font-weight: 700; color: #0f172a; margin-left: 8px; }
.topbar-clock { margin-left: auto; font-size: 13px; color: #64748b; }

.page-header { padding: 20px 0 12px; }
.page-title { font-size: 28px; font-weight: 700; color: #0f172a; }
.page-sub { font-size: 13px; color: #64748b; margin-top: 4px; }

.kpi-row { display: flex; gap: 12px; margin: 16px 0; }
.kpi-card {
    flex: 1; background: #fff; border: 1px solid #e8ecf0; border-radius: 12px;
    padding: 14px 18px; box-shadow: 0 1px 3px rgba(15,23,42,.04);
}
.kpi-label { font-size: 11px; font-weight: 600; color: #64748b; letter-spacing: .05em; }
.kpi-value { font-size: 26px; font-weight: 700; color: #0f172a; margin-top: 4px; }

.section-card {
    background: #fff; border: 1px solid #e8ecf0; border-radius: 12px;
    padding: 18px 20px; margin-bottom: 14px;
    box-shadow: 0 1px 3px rgba(15,23,42,.04);
}
.section-title {
    font-size: 13px; font-weight: 700; color: #2563eb;
    margin-bottom: 12px; padding-bottom: 8px; border-bottom: 1px solid #f1f5f9;
}

[data-testid="stButton"] > button {
    border-radius: 8px !important; font-weight: 600 !important;
}
</style>
""", unsafe_allow_html=True)

now_str = datetime.now(TZ).strftime("%Y/%m/%d  %H:%M")
st.markdown(f"""
<div class="topbar">
  <div class="topbar-inner">
    <span class="topbar-logo">🍋</span>
    <span class="topbar-name">Lemon Portal</span>
    <span class="topbar-clock">🕐 {now_str}</span>
  </div>
</div>
""", unsafe_allow_html=True)

pages = ["主控表", "手動執行", "Order 排程", "Salary 排程", "狀態"]
if "page" not in st.session_state:
    st.session_state.page = "主控表"

cols = st.columns(len(pages))
for i, p in enumerate(pages):
    with cols[i]:
        if st.button(p, use_container_width=True, type="primary" if st.session_state.page == p else "secondary"):
            st.session_state.page = p
            st.rerun()

page = st.session_state.page

st.markdown(f"""
<div class="page-header">
  <div class="page-title">{page}</div>
  <div class="page-sub">tool-system 排程控制台</div>
</div>
""", unsafe_allow_html=True)


def run_and_show(label: str, func, **kwargs):
    with st.spinner(f"執行 {label}…"):
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                code = func(**kwargs)
            output = buf.getvalue().strip()
        except Exception as exc:
            st.error(f"錯誤：{exc}")
            return
    if code == 0:
        st.success(f"{label} 完成")
    else:
        st.error(f"{label} 失敗")
    if output:
        with st.container(border=True):
            st.code(output, language="text")


if page == "主控表":
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="kpi-card"><div class="kpi-label">排程中樞</div><div class="kpi-value">Tool</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="kpi-card"><div class="kpi-label">主控表</div><div class="kpi-value">排程設定</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="kpi-card"><div class="kpi-label">派送對象</div><div class="kpi-value">order / salary</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-card"><div class="section-title">主控表內容</div>', unsafe_allow_html=True)
    if st.button("讀取排程設定"):
        try:
            from apps.tool.shared.gsheet_tools import load_master_schedule
            rows = load_master_schedule()
            if rows:
                import pandas as pd
                df = pd.DataFrame(rows)
                cols = [c for c in ["啟用", "功能代號", "功能名稱", "時間", "頻率", "系統名稱"] if c in df.columns]
                st.dataframe(df[cols].head(30) if cols else df.head(30), use_container_width=True, hide_index=True)
            else:
                st.warning("沒有資料")
        except Exception as exc:
            st.error(str(exc))
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "手動執行":
    st.markdown('<div class="section-card"><div class="section-title">手動觸發</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cloud Schedule Router（dry-run）", use_container_width=True, type="primary"):
            from apps.tool.schedules.cloud_schedule import run
            run_and_show("Router", run, dry_run=True)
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
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "Order 排程":
    st.caption("這些功能由 tool-system 主控表派送，這裡可手動測試")
    with st.container(border=True):
        c1, c2 = st.columns(2)
        env = c1.selectbox("環境", ["prod", "dev"])
        regions = c2.multiselect("地區", ["台北", "台中"], default=["台北", "台中"])
        dry = st.checkbox("只查詢不寫日曆", value=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("ATM 未付款檢查", use_container_width=True):
            from apps.order.schedules.atm_unpaid_schedule import run
            run_and_show("ATM 未付款", run, env=env, regions=tuple(regions), dry_run=dry)
        if st.button("檸檬人待換專員", use_container_width=True):
            from apps.order.schedules.lemon_ren_clear_schedule import run
            run_and_show("檸檬人", run, env=env, regions=tuple(regions), dry_run=dry)
    with col2:
        if st.button("金額期間檢查", use_container_width=True):
            from apps.order.schedules.price_period_check_schedule import run
            from datetime import date
            run_and_show("金額期間", run, env=env, today=date.today(), regions=tuple(regions), dry_run=dry)
        if st.button("客人備註查詢", use_container_width=True):
            from apps.order.schedules.customer_memo_schedule import run
            from datetime import date
            run_and_show("客人備註", run, env=env, today=date.today(), regions=tuple(regions), dry_run=dry)

elif page == "Salary 排程":
    st.caption("這些功能由 tool-system 主控表派送")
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

elif page == "狀態":
    st.markdown("""
    **架構**
    - Tool 讀主控表「排程設定」，依功能代號決定何時派送
    - Order 的排程由 Tool 派送
    - Salary 的排程由 Tool 派送
    - 共用 `lemon_shared`（Sheets / Log / 日曆 / 帳密）
    """)
    st.info("完整業務邏輯仍持續搬入中。目前可確認主控表內容與手動觸發排程。")
