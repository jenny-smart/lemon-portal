# lemon-portal

Lemon Home 三系統（tool-system / order-system / salary-system）共用模組與逐步整合入口。

## 目前狀態

- `src/lemon_shared/`：共用基礎設施（gsheet 節流、執行 Log、日曆、地區帳密／後台登入骨架）
- `apps/order/shared/`：order 系統核心工具
- `apps/tool/shared/`：tool 系統核心工具
- `apps/salary/modules/`：salary 系統核心工具

## 安裝

```bash
pip install -e .
# 或
pip install git+https://github.com/jenny-smart/lemon-portal.git
```

## 使用範例

```python
from apps.order.shared.gsheet_tools import build_order_gsheet_client
from apps.tool.shared.execution_log_tools import log_tool_execution
from apps.salary.modules.calendar_tools import write_salary_schedule_result
```

## 環境變數

| 變數 | 用途 |
|------|------|
| `GOOGLE_SERVICE_ACCOUNT_JSON` | 服務帳號 JSON |
| `MASTER_SHEET_ID` 或 `GOOGLE_SHEET_ID` | 主控表 ID |
| `SCHEDULE_NOTICE_CALENDAR_ID` | 排程結果日曆 |
| `BACKEND_BASE_URL` | 後台網址 |
| `TAIPEI_EMAIL` / `TAIPEI_PASSWORD` 等 | 各地區帳密 |
