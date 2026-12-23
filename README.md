# lemon-portal

Lemon Home 三系統（tool-system / order-system / salary-system）共用模組。

## 安裝

```bash
# editable install（開發用）
pip install -e .

# 或從 GitHub
pip install git+https://github.com/jenny-smart/lemon-portal.git
```

## 使用範例

```python
from lemon_shared.gsheet import build_client

client = build_client(service_account_json)
spreadsheet = client.open_by_key(spreadsheet_id)
```

## 模組

- `gsheet`：帶配額節流的 Google Sheets client
- `backend_auth`：地區帳密載入與後台登入
- `calendar`：日曆通知（`write_event` / `write_schedule_result`）
- `execution_log`：主控表執行 Log（`log_execution`）
- `regions`：地區清單與環境變數對應

## 環境變數

| 變數 | 用途 |
|------|------|
| `GOOGLE_SERVICE_ACCOUNT_JSON` | 服務帳號 JSON（Sheets / Calendar 用） |
| `SCHEDULE_NOTICE_CALENDAR_ID` | 排程結果日曆 ID |
| `BACKEND_BASE_URL` | 後台網址（登入用） |
| `TAIPEI_EMAIL` / `TAIPEI_PASSWORD` 等 | 各地區後台帳密 |
