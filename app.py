"""lemon-portal：tool-system 操作功能。

選功能 → 直接操作（產生報表）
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
[data-testid="stAppViewContainer"] { background: #f5f6f8; }
.block-container { padding: 1rem 2rem 3rem !important; max-width: 900px !important; }
.header { display: flex; align-items: center; gap: 10px; padding-bottom: 12px; border-bottom: 1px solid #e5e5e5; margin-bottom: 16px; }
.header-title { font-size: 20px; font-weight: 700; color: #111; }
.header-sub { font-size: 12px; color: #666; }
</style>
""", unsafe_allow_html=True)

FUNCTIONS = {
    "排班統計表": "產生排班統計表",
    "專員班表": "產生專員班表",
    "專員個資": "產生專員個資",
    "訂單資料": "產生訂單資料",
    "業績報表": "產生業績報表",
    "上下半月訂單": "產生上下半月訂單",
}

st.markdown("""
<div class="header">
  <span style="font-size:26px">🍋</span>
  <div>
    <div class="header-title">Lemon Portal</div>
    <div class="header-sub">tool-system 操作</div>
  </div>
</div>
""", unsafe_allow_html=True)

func = st.selectbox("選擇功能", list(FUNCTIONS.keys()))

st.markdown("---")

st.markdown(f"### {func}")
st.caption(FUNCTIONS[func])

if func == "上下半月訂單":
    col1, col2 = st.columns(2)
    year_month = col1.text_input("年月", placeholder="202612")
    half = col2.selectbox("半月", ["1", "2"])
    city = st.selectbox("地區", ["全部", "台北", "台中", "桃園", "新竹", "高雄"])
    if st.button("產生", type="primary"):
        st.info("上下半月訂單邏輯搬入中")

elif func == "業績報表":
    if st.button("產生業績報表", type="primary"):
        st.info("業績報表邏輯搬入中")

else:
    if st.button(f"產生{func}", type="primary"):
        st.info(f"{func}邏輯搬入中")
