"""Input sanitization utilities for preventing injection attacks."""

import html
import re

SQL_INJECTION_PATTERNS = [
    r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|EXEC|UNION)\b)",
    r"(--|;|/\*|\*/)",
    r"(\bOR\b\s+\d+\s*=\s*\d+)",
]

CYPHER_INJECTION_PATTERNS = [
    r"(\bMATCH\b|\bCREATE\b|\bDELETE\b|\bMERGE\b|\bSET\b)",
    r"(\bRETURN\b.*\bAS\b)",
]


def sanitize_html(text: str) -> str:
    return html.escape(text, quote=True)


def sanitize_search_query(query: str) -> str:
    sanitized = query.strip()
    sanitized = re.sub(r"[<>\"';\\]", "", sanitized)
    sanitized = sanitized[:2000]
    return sanitized


def detect_sql_injection(text: str) -> bool:
    for pattern in SQL_INJECTION_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            return True
    return False


def sanitize_filename(filename: str) -> str:
    sanitized = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", filename)
    sanitized = sanitized.strip(". ")
    return sanitized[:255]
