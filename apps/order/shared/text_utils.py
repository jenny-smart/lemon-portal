"""通用文字 / 電話 / 日期 / 時段解析（lemon-portal 版本）。

從原 order-system/shared/text_parsing.py 抽出純函式，
移除對 orders / booking_flow 的依賴。
"""

from __future__ import annotations

import re
from datetime import date, datetime

import pandas as pd


def is_blank(value) -> bool:
    return str(value).strip() in ("", "nan", "None")


def normalize_phone(phone_value) -> str:
    phone = str(phone_value).strip().replace(".0", "")
    phone = re.sub(r"\D", "", phone)
    if len(phone) == 9:
        phone = "0" + phone
    return phone


def normalize_text_for_parse(text) -> str:
    return re.sub(r"\s+", "", str(text or ""))


def normalize_addr_for_match(addr) -> str:
    return re.sub(r"\s+", "", str(addr or "")).strip()


def same_address(a, b) -> bool:
    return normalize_addr_for_match(a) == normalize_addr_for_match(b)


def first_nonzero(*values, default: str = "0") -> str:
    for value in values:
        text = str(value if value is not None else "").strip()
        if text not in ("", "0", "0.0", "nan", "None"):
            return text
    return str(default)


def parse_date_value(date_value) -> datetime:
    if isinstance(date_value, pd.Timestamp):
        return date_value.to_pydatetime()
    text = str(date_value).strip()
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M:%S"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            pass
    raise ValueError(f"無法解析日期: {date_value}")


def get_date_str(date_value) -> str:
    return parse_date_value(date_value).strftime("%Y-%m-%d")


def is_weekend(date_value) -> bool:
    return parse_date_value(date_value).weekday() >= 5


def parse_time_slot(start_time_str, end_time_str) -> tuple[int, int, int, int]:
    if not str(start_time_str).strip() or not str(end_time_str).strip():
        raise ValueError(f"開始時間或結束時間為空：{start_time_str} / {end_time_str}")

    def to_hm(t):
        text = str(t).strip()
        parts = text.split(":")
        if not parts or not parts[0].strip():
            raise ValueError(f"時間格式錯誤：{t}")
        h = int(parts[0])
        m = int(parts[1]) if len(parts) > 1 and parts[1].strip() else 0
        return h, m

    sh, sm = to_hm(start_time_str)
    eh, em = to_hm(end_time_str)
    return sh, sm, eh, em


def calc_hours_from_time(start_time_str, end_time_str) -> float | None:
    sh, sm, eh, em = parse_time_slot(start_time_str, end_time_str)
    hours = (eh - sh) + (em - sm) / 60.0
    return hours if hours > 0 else None


def calc_effective_hours_from_time(start_time_str, end_time_str) -> float | None:
    hours = calc_hours_from_time(start_time_str, end_time_str)
    if hours is None:
        return None
    if hours >= 7:
        hours -= 1
    return hours


def normalize_period_text(start_time_str, end_time_str) -> str:
    sh, sm, eh, em = parse_time_slot(start_time_str, end_time_str)
    return f"{sh:02d}:{sm:02d}-{eh:02d}:{em:02d}"


def display_period_text(start_time_str, end_time_str) -> str:
    sh, sm, eh, em = parse_time_slot(start_time_str, end_time_str)
    return f"{sh:02d}:{sm:02d} - {eh:02d}:{em:02d}"
