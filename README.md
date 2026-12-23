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
- `backend_auth`：地區帳密載入與後台登入（待實作）
- `calendar`：日曆通知（待實作）
- `execution_log`：主控表執行 Log（待實作）
- `regions`：地區清單與環境變數對應
