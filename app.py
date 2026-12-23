"""lemon-portal 統一 Streamlit 入口。

以 tool-system 排程中樞為主。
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

st.set_page_config(page_title="Lemon Portal", page_icon="🍋", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&family=Space+Grotesk:wght@500;700&display=swap');
:root {
    --lemon: #F5C518; --lemon-dark: #D4A017; --lemon-soft: #FFFBEA;
    --lemon-mid: #FFF3C4; --charcoal: #1C1C1E; --ink: #3A3A3C;
    --muted: #8E8E93; --border: #E5E5EA; --radius: 14px;
}
html, body, [class*="css"] { font-family: 'Noto Sans TC', sans-serif; color: var(--charcoal); }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stAppViewContainer"] { background: #FAFAFA; }
.block-container { padding-top: 1.5rem !important; padding-bottom: 2rem !important; max-width: 1100px !important; }
.hero {
    background: linear-gradient(135deg, #FFFDF0 0%, #FFFBEA 100%);
    border: 1.5px solid var(--lemon-mid); border-radius: var(--radius);
    padding: 1.6rem 2rem; margin-bottom: 1.5rem;
    display: flex; align-items: center; gap: 1rem;
    box-shadow: 0 2px 12px rgba(245,197,24,0.10);
}
.hero-emoji { font-size: 2.6rem; line-height: 1; }
.hero-title { font-family: 'Space Grotesk', sans-serif; font-size: 1.7rem; font-weight: 700; color: var(--charcoal); }
.hero-sub { color: var(--ink); font-size: 0.9rem; margin-top: 0.2rem; opacity: 0.75; }
[data-testid="stButton"] > button { border-radius: 10px !important; font-weight: 600 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="hero-emoji">🍋</div>
  <div>
    <div class="hero-title">Lemon Portal</div>
    <div class="hero-sub">以 tool-system 排程中樞為主</div>
  </div>
</div>
""", unsafe_allow_html=True)

tab_tool, tab_order, tab_salary, tab_status = st.tabs(["🔧 Tool（排程中樞）", "📦 Order", "💰 Salary", "ℹ️ 狀態"])


def run_and_show(label: str, func, *args, **kwargs):
    with st.spinner(f"正在執行 {label}…"):
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                code = func(*args, **kwargs)
            output = buf.getvalue().strip()
        except Exception as exc:
            st.error(f"❌ {label} 發生錯誤")
            st.exception(exc)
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
                elif "略過" in line or line.startswith("RANGE"):
                    st.info(line)
                else:
                    st.write(line)
    else:
        st.info("沒有輸出訊息")
    return code


# ==================== Tool（主） ====================
with tab_tool:
    from apps.tool.ui import render as render_tool
    render_tool()

# ==================== Order ====================
with tab_order:
    st.markdown("##### Order 排程（由 tool-system 派送）")
    st.caption("這些功能的排程時間由主控表決定，這裡可手動測試")

    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        env = c1.selectbox("環境", ["prod", "dev"], index=0, key="order_env")
        regions = c2.multiselect("地區", ["台北", "台中"], default=["台北", "台中"], key="order_regions")
        dry_run = c3.checkbox("只查詢不寫日曆", value=True, key="order_dry")
        today = date.today()
        date_to = st.date_input("日期", value=today, key="order_to")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("ATM 未付款檢查", use_container_width=True):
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

# ==================== Salary ====================
with tab_salary:
    st.markdown("##### Salary 排程（由 tool-system 派送）")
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
    c1, c2, c3 = st.columns(3)
    c1.metric("排程中樞", "Tool")
    c2.metric("主控表", "排程設定")
    c3.metric("派送對象", "order / salary")
    st.markdown("---")
    st.markdown("""
    **架構**
    - **Tool** 讀主控表「排程設定」，依功能代號決定何時派送
    - **Order** 的排程由 Tool 派送（atm_unpaid、customer_memo_daily 等）
    - **Salary** 的排程由 Tool 派送（salary_create_period、salary_live_estimate）
    - 三者共用 `lemon_shared`（Sheets / Log / 日曆 / 帳密）
    """)
