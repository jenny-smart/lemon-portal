"""lemon-portal：完整功能選單介面。

先把所有功能列出，讓使用者知道可以做什麼。
功能背後的邏輯之後逐步搬入。
"""

from __future__ import annotations

import sys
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
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;700&display=swap');
html, body, [class*="css"] { font-family: 'Noto Sans TC', sans-serif; }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stAppViewContainer"] { background: #fafafa; }
.block-container { padding: 1rem 1.5rem 3rem !important; max-width: 1100px !important; }

.header {
    display: flex; align-items: center; gap: 10px;
    padding-bottom: 14px; border-bottom: 1px solid #eee; margin-bottom: 16px;
}
.header-title { font-size: 20px; font-weight: 700; color: #111; }
.header-sub { font-size: 12px; color: #888; }

.cat-title { font-size: 13px; font-weight: 700; color: #555; margin: 16px 0 8px; }
</style>
""", unsafe_allow_html=True)

ORDER_FUNCTIONS = {
    "A. 建單／成單": [
        ("批次建單", "從 Google Sheet 逐列建單"),
        ("批次建單優化", "同電話＋地址分組批次建單"),
        ("批次建單優化＋雲端批次成單", "雲端執行批次成單"),
        ("評價預約成單", "從評價預約分頁成單"),
        ("檸檬保留單建單", "建立檸檬保留單"),
        ("檸檬保留單取消", "批次取消檸檬保留單"),
        ("建立儲值金訂單", "建立儲值金訂單"),
        ("訂單轉換", "訂單轉換"),
        ("儲值金補價差", "儲值金補價差"),
    ],
    "B. 訂單附屬": [
        ("未配班檢查", "檢查未配班並成立保留單或記錄"),
        ("未配班提醒", "定時檢查未配班人數並提醒"),
        ("檸檬人統計", "統計檸檬人待換專員進度"),
        ("檸檬人換正式專員", "把檸檬人換成正式專員"),
        ("排班管理", "排班相關操作"),
        ("專員收現", "專員收現加減時回報"),
    ],
    "C. 客服備註": [
        ("訂單客服備註", "訂單客服備註操作"),
        ("客人備註查詢", "查詢客人備註"),
        ("儲值獎金備註", "儲值金訂單客服備註"),
    ],
    "D. 稽核比對": [
        ("金額期間檢查", "檢查改期後金額是否正確"),
        ("代客預訂LINE比對", "代客預訂訂單貼到 line比對分頁"),
        ("近日期訂單檢查", "檢查同電話近日期訂單"),
        ("代客預訂付款發票檢查", "檢查代客預訂付款與發票"),
        ("查詢無LINE連結訂單", "找出沒有 LINE 連結的訂單"),
        ("後台／Google 日曆雙向比對", "比對後台與日曆"),
        ("雙向訂單檢查", "訂單一致性檢查"),
    ],
    "E. 會員／客戶": [
        ("會員手機查詢", "用姓名查會員手機"),
        ("會員喜好設定", "設定會員喜好"),
        ("整理姓名／電話連結", "工作表姓名加 LINE 連結、電話加查詢連結"),
        ("檸檬保留刪除地址", "清理檸檬保留帳號地址"),
    ],
    "F. 評價／其他": [
        ("評價管理客訴", "不滿意評價轉客訴"),
        ("評價管理預約下次服務", "評價預約下次服務"),
        ("週末服務 LINE 提醒", "週末服務提醒"),
        ("專員隔日上班提醒", "專員隔日上班提醒"),
        ("颱風假訂單移轉", "颱風假訂單移轉"),
    ],
}

SALARY_FUNCTIONS = {
    "期別管理": [
        ("建立期別", "建立期別資料夾與檔案"),
        ("即時估薪", "即時估薪試算"),
    ],
    "結算": [
        ("金流對帳", "金流對帳"),
        ("清潔承攬結算", "清潔承攬結算"),
        ("其他承攬結算", "其他承攬結算"),
    ],
}

TOOL_FUNCTIONS = {
    "主控": [
        ("主控表", "查看主控表內容"),
        ("排程設定", "查看與設定排程"),
        ("業績報表", "業績報表"),
    ],
    "執行": [
        ("手動執行", "手動執行排程"),
        ("Log 監控", "查看執行紀錄"),
    ],
}

st.markdown("""
<div class="header">
  <span style="font-size:28px">🍋</span>
  <div>
    <div class="header-title">Lemon Portal</div>
    <div class="header-sub">選擇系統 → 選擇功能</div>
  </div>
</div>
""", unsafe_allow_html=True)

system = st.radio("系統", ["Order 訂單", "Salary 薪資", "Tool 排程中樞"], horizontal=True)

st.markdown("---")

def show_functions(categories: dict):
    for cat, funcs in categories.items():
        st.markdown(f'<div class="cat-title">{cat}</div>', unsafe_allow_html=True)
        for name, desc in funcs:
            with st.container(border=True):
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"**{name}**")
                    st.caption(desc)
                with col2:
                    if st.button("進入", key=f"btn_{name}", use_container_width=True):
                        st.session_state.selected = name
                        st.rerun()

if system == "Order 訂單":
    show_functions(ORDER_FUNCTIONS)
elif system == "Salary 薪資":
    show_functions(SALARY_FUNCTIONS)
else:
    show_functions(TOOL_FUNCTIONS)

if "selected" in st.session_state and st.session_state.selected:
    st.markdown("---")
    st.markdown(f"### {st.session_state.selected}")
    st.info("此功能的操作介面開發中。功能邏輯將逐步從原系統搬入。")
    if st.button("返回"):
        del st.session_state.selected
        st.rerun()
