"""日曆通知。"""

from __future__ import annotations

import os
from datetime import datetime, timedelta
from typing import Any

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build


def _get_calendar_service(service_account_json: str | dict | None = None):
    sa_json = service_account_json or os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON")
    if not sa_json:
        raise RuntimeError("缺少 GOOGLE_SERVICE_ACCOUNT_JSON")

    if isinstance(sa_json, str):
        import json
        info = json.loads(sa_json)
    else:
        info = sa_json

    scopes = ["https://www.googleapis.com/auth/calendar"]
    creds = Credentials.from_service_account_info(info, scopes=scopes)
    return build("calendar", "v3", credentials=creds, cache_discovery=False)


def write_event(
    summary: str,
    description: str,
    start: datetime,
    end: datetime | None = None,
    calendar_id: str | None = None,
    service_account_json: str | dict | None = None,
) -> str:
    """寫入 Google Calendar 事件，回傳 event_id。"""
    if end is None:
        end = start + timedelta(minutes=30)

    calendar_id = calendar_id or os.environ.get("SCHEDULE_NOTICE_CALENDAR_ID")
    if not calendar_id:
        raise RuntimeError("缺少 SCHEDULE_NOTICE_CALENDAR_ID")

    service = _get_calendar_service(service_account_json)

    event = {
        "summary": summary,
        "description": description,
        "start": {"dateTime": start.isoformat(), "timeZone": "Asia/Taipei"},
        "end": {"dateTime": end.isoformat(), "timeZone": "Asia/Taipei"},
    }

    created = service.events().insert(calendarId=calendar_id, body=event).execute()
    return created["id"]


def write_schedule_result(
    function_name: str,
    success: bool,
    detail: str,
    calendar_id: str | None = None,
    service_account_json: str | dict | None = None,
) -> str:
    """統一格式寫入排程結果：【排程】功能名稱 ✅ / ❌"""
    emoji = "✅" if success else "❌"
    summary = f"【排程】{function_name} {emoji}"
    now = datetime.now()
    return write_event(
        summary=summary,
        description=detail,
        start=now,
        end=now + timedelta(minutes=15),
        calendar_id=calendar_id,
        service_account_json=service_account_json,
    )
