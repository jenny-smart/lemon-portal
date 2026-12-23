# lemon-portal

Lemon Home 三系統（tool-system / order-system / salary-system）共用模組與逐步整合入口。

## 目前狀態

- `src/lemon_shared/`：共用基礎設施（gsheet 節流、執行 Log、日曆、地區帳密／後台登入骨架）
- `apps/order/shared/`：order 系統核心工具（第一階段已搬入並改用 lemon_shared）

## 安裝

```bash
pip install -e .
# 或
pip install git+https://github.com/jenny-smart/lemon-portal.git
```

## 使用範例（order 核心）

```python
from apps.order.shared.gsheet_tools import build_order_gsheet_client, load_worksheet_as_df
from apps.order.shared.execution_log_tools import log_order_execution
from apps.order.shared.calendar_tools import write_order_schedule_result
from apps.order.shared.backend_tools import get_order_backend_session

client = build_order_gsheet_client()
ws, df = load_worksheet_as_df(spreadsheet_id, "工作表名稱")

log_order_execution("atm_unpaid", "成功", "完成")
write_order_schedule_result("atm_unpaid", success=True, detail="完成")
session = get_order_backend_session("台北")
```

## 環境變數

| 變數 | 用途 |
|------|------|
| `GOOGLE_SERVICE_ACCOUNT_JSON` | 服務帳號 JSON |
| `MASTER_SHEET_ID` 或 `GOOGLE_SHEET_ID` | 主控表 ID |
| `SCHEDULE_NOTICE_CALENDAR_ID` | 排程結果日曆 |
| `BACKEND_BASE_URL` | 後台網址 |
| `TAIPEI_EMAIL` / `TAIPEI_PASSWORD` 等 | 各地區帳密 |
