"""lemon-portal：可操作的排程控制台。

讓使用者清楚知道：
1. 現在有哪些排程
2. 如何手動執行
3. 結果在哪裡看
"""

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
[data-testid="stAppViewContainer"] { background: #f7f8fa; }
.block-container { padding: 1rem 2rem 3rem !important; max-width: 1000px !important; }

.header {
    display: flex; align-items: center; gap: 12px;
    padding-bottom: 16px; border-bottom: 1px solid #e5e7eb; margin-bottom: 20px;
}
.header-logo { font-size: 32px; }
.header-title { font-size: 22px; font-weight: 700; color: #111; }
.header-sub { font-size: 13px; color: #6b7280; }

.card {
    background: #fff; border: 1px solid #e5e7eb; border-radius: 12px;
    padding: 20px; margin-bottom: 16px;
}
.card-title { font-size: 15px; font-weight: 700; color: #111; margin-bottom: 4px; }
.card-desc { font-size: 13px; color: #6b7280; margin-bottom: 14px; }

.result-box {
    background: #f9fafb; border-radius: 8px; padding: 12px 14px;
    font-size: 13px; line-height: 1.6; margin-top: 12px;
}
.result-ok { border-left: 3px solid #22c55e; }
.result-err { border-left: 3px solid #ef4444; }
</style>
""", unsafe_allow_html=True)

now = datetime.now(TZ).strftime("%Y/%m/%d %H:%M")
st.markdown(f"""
<div class="header">
  <span class="header-logo">🍋</span>
  <div>
    <div class="header-title">Lemon Portal</div>
    <div class="header-sub">排程控制台 · {now}</div>
  </div>
</div>
""", unsafe_allow_html=True)

menu = ["查看排程", "手動執行", "執行紀錄"]
if "menu" not in st.session_state:
    st.session_state.menu = "查看排程"

cols = st.columns(len(menu))
for i, m in enumerate(menu):
    with cols[i]:
        if st.button(m, use_container_width=True,
                     type="primary" if st.session_state.menu == m else "secondary",
                     key=f"nav_{m}"):
            st.session_state.menu = m
            st.rerun()

st.markdown("<br>", unsafe_allow_html=True)


def run_task(label: str, func, **kwargs):
    with st.spinner(f"執行中：{label}"):
        buf = io.StringIO()
        try:
            with redirect_stdout(buf):
                code = func(**kwargs)
            output = buf.getvalue().strip()
        except Exception as exc:
            st.markdown(f'<div class="result-box result-err">❌ 錯誤：{exc}</div>', unsafe_allow_html=True)
            return
    if code == 0:
        st.markdown(f'<div class="result-box result-ok">✅ {label} 完成</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="result-box result-err">❌ {label} 失敗</div>', unsafe_allow_html=True)
    if output:
        with st.expander("查看詳細輸出"):
            st.code(output, language="text")


if st.session_state.menu == "查看排程":
    st.markdown("""
    <div class="card">
      <div class="card-title">主控表「排程設定」</div>
      <div class="card-desc">這裡列出所有排程。啟用的排程會在指定時間自動執行。</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("讀取排程清單", type="primary"):
        try:
            from apps.tool.shared.gsheet_tools import load_master_schedule
            rows = load_master_schedule()
            if not rows:
                st.warning("主控表沒有資料，或工作表不存在")
            else:
                import pandas as pd
                df = pd.DataFrame(rows)
                show = [c for c in ["啟用", "功能名稱", "時間", "頻率", "系統名稱"] if c in df.columns]
                if show:
                    st.dataframe(df[show], use_container_width=True, hide_index=True)
                else:
                    st.dataframe(df, use_container_width=True, hide_index=True)
                st.caption(f"共 {len(rows)} 筆")
        except Exception as exc:
            st.error(f"讀取失敗：{exc}")

    st.markdown("""
    <div class="card">
      <div class="card-title">排程分類</div>
      <div class="card-desc">排程依功能分成以下類型</div>
    </div>
    """, unsafe_allow_html=True)

    cats = {
        "日排程": "每天固定時間跑（訂單資料、工作人員、業績報表等）",
        "外場／服務": "外場排程、服務排程",
        "財務": "固定費用、營收對帳、存提款",
        "月排程": "上下半月訂單、退款、儲值金結算",
        "派送到 Order": "ATM 未付款、客人備註、檸檬人、金額期間檢查",
        "派送到 Salary": "建立期別、即時估薪",
    }
    for name, desc in cats.items():
        with st.expander(name):
            st.write(desc)

elif st.session_state.menu == "手動執行":
    st.markdown("""
    <div class="card">
      <div class="card-title">手動執行排程</div>
      <div class="card-desc">選擇要執行的功能。dry-run 只檢查不實際派送。</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**排程中樞**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("檢查現在該跑哪些（dry-run）", use_container_width=True, type="primary"):
            from apps.tool.schedules.cloud_schedule import run
            run_task("檢查排程", run, dry_run=True)
    with col2:
        if st.button("產生每日摘要", use_container_width=True):
            from apps.tool.schedules.daily_digest import run
            run_task("每日摘要", run)

    st.markdown("---")

    st.markdown("**Order 相關**")
    with st.container(border=True):
        c1, c2 = st.columns(2)
        env = c1.selectbox("環境", ["prod", "dev"], key="o_env")
        regions = c2.multiselect("地區", ["台北", "台中"], default=["台北", "台中"], key="o_reg")
        dry = st.checkbox("只查詢不寫日曆", value=True, key="o_dry")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("ATM 未付款檢查", use_container_width=True):
            from apps.order.schedules.atm_unpaid_schedule import run
            run_task("ATM 未付款", run, env=env, regions=tuple(regions), dry_run=dry)
        if st.button("檸檬人待換專員", use_container_width=True):
            from apps.order.schedules.lemon_ren_clear_schedule import run
            run_task("檸檬人", run, env=env, regions=tuple(regions), dry_run=dry)
    with col2:
        if st.button("金額期間檢查", use_container_width=True):
            from apps.order.schedules.price_period_check_schedule import run
            from datetime import date
            run_task("金額期間", run, env=env, today=date.today(), regions=tuple(regions), dry_run=dry)
        if st.button("客人備註查詢", use_container_width=True):
            from apps.order.schedules.customer_memo_schedule import run
            from datetime import date
            run_task("客人備註", run, env=env, today=date.today(), regions=tuple(regions), dry_run=dry)

    st.markdown("---")

    st.markdown("**Salary 相關**")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("建立期別", use_container_width=True):
            from apps.salary.schedules.salary_create_period import run
            run_task("建立期別", run)
        if st.button("即時估薪", use_container_width=True):
            from apps.salary.schedules.live_estimate import run
            run_task("即時估薪", run)
    with col2:
        if st.button("金流對帳", use_container_width=True):
            from apps.salary.schedules.payment_reconciliation import run
            run_task("金流對帳", run)
        if st.button("清潔承攬", use_container_width=True):
            from apps.salary.schedules.cleaning_contract import run
            run_task("清潔承攬", run)

elif st.session_state.menu == "執行紀錄":
    st.markdown("""
    <div class="card">
      <div class="card-title">執行紀錄</div>
      <div class="card-desc">這裡會顯示最近的執行結果。完整紀錄在主控表的 Log 分頁。</div>
    </div>
    """, unsafe_allow_html=True)

    st.info("執行紀錄功能開發中。目前請到主控表查看 Log 分頁。")
