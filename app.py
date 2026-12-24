"""lemon-portal：tool-system 操作功能。

依分類：日排程、月排程、外場排程、財務、服務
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

CATEGORIES = {
    "日排程": ["排班統計表", "專員班表", "訂單資料", "專員個資", "業績報表"],
    "月排程": ["上下半月訂單", "退款報表", "預收報表", "儲值金結算", "儲值金預收"],
    "外場排程": ["外場排程", "專員名冊", "專員調薪", "請款審核", "訓練費", "訓練簽到"],
    "財務": ["固定費用", "固定費用郵件", "固定費用匯款", "營收對帳", "存提款報表"],
    "服務": ["服務排程", "清潔異動檢查", "清潔異動掃描", "清潔異動回填"],
}

st.markdown("""
<div class="header">
  <span style="font-size:26px">🍋</span>
  <div>
    <div class="header-title">Lemon Portal</div>
    <div class="header-sub">tool-system</div>
  </div>
</div>
""", unsafe_allow_html=True)

category = st.radio("分類", list(CATEGORIES.keys()), horizontal=True)

funcs = CATEGORIES[category]
func = st.selectbox("功能", funcs)

st.markdown("---")

st.markdown(f"### {func}")

if func == "上下半月訂單":
    col1, col2 = st.columns(2)
    year_month = col1.text_input("年月", placeholder="202612")
    half = col2.selectbox("半月", ["1", "2"])
    city = st.selectbox("地區", ["全部", "台北", "台中", "桃園", "新竹", "高雄"])
    if st.button("產生", type="primary"):
        st.info("邏輯搬入中")

elif func in ["排班統計表", "專員班表", "訂單資料", "專員個資", "業績報表"]:
    if st.button(f"產生{func}", type="primary"):
        st.info("邏輯搬入中")

else:
    if st.button(f"執行{func}", type="primary"):
        st.info("邏輯搬入中")
