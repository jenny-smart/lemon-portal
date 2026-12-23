"""後台訂單列表 HTML 簡易解析（lemon-portal 版本）。

後台 /purchase 多數回傳 HTML。此模組從 HTML 中抽出訂單編號與基本資訊。
"""

from __future__ import annotations

import re
from typing import Any


ORDER_NO_RE = re.compile(r"\b(LC|TT)\d{6,}\b", re.IGNORECASE)
DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
STATUS_RE = re.compile(r"(待付款|已付款|取消訂單|已退款|已完成|服務中)")


def parse_purchase_list_html(html: str) -> list[dict[str, Any]]:
    if not html:
        return []
    results: list[dict[str, Any]] = []
    chunks = re.split(r'<div[^>]*class="[^"]*(?:order|purchase|card|row)[^"]*"[^>]*>', html, flags=re.I)
    if len(chunks) <= 1:
        chunks = [html]
    seen = set()
    for chunk in chunks:
        nos = ORDER_NO_RE.findall(chunk)
        if not nos:
            continue
        order_no = nos[0].upper()
        if order_no in seen:
            continue
        seen.add(order_no)
        item: dict[str, Any] = {"order_no": order_no}
        dm = DATE_RE.search(chunk)
        if dm:
            item["date"] = dm.group(1)
        sm = STATUS_RE.search(chunk)
        if sm:
            item["status"] = sm.group(1)
        results.append(item)
    return results


def count_orders(html: str) -> int:
    return len(parse_purchase_list_html(html))
