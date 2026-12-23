"""lemon-portal 本地啟動說明。

```bash
cd lemon-portal
pip install -e .
pip install streamlit
streamlit run app.py
```

環境變數（至少）：
- GOOGLE_SERVICE_ACCOUNT_JSON 或 GOOGLE_SERVICE_ACCOUNT
- MASTER_SPREADSHEET_ID
- SCHEDULE_NOTICE_CALENDAR_ID
- 各區後台帳密（例如 TAIPEI_BACKEND_EMAIL / TAIPEI_BACKEND_PASSWORD）
"""
