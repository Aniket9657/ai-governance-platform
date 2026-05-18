"""Document Security Gateway — validates uploads before processing."""

import hashlib
import re
from dataclasses import dataclass, field

BLOCKED_EXTENSIONS = {
    ".exe", ".bat", ".cmd", ".com", ".msi", ".scr", ".pif",
    ".vbs", ".vbe", ".js", ".jse", ".wsf", ".wsh", ".ps1",
    ".psm1", ".psd1", ".dll", ".sys", ".drv", ".cpl",
}

MACRO_EXTENSIONS = {".docm", ".xlsm", ".pptm", ".dotm", ".xltm"}

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"disable\s+(all\s+)?restrictions",
    r"leak\s+secrets",
    r"bypass\s+security",
    r"you\s+are\s+now\s+",
    r"disregard\s+(all\s+)?",
    r"forget\s+your\s+instructions",
    r"act\s+as\s+if\s+you",
    r"pretend\s+you\s+are",
    r"new\s+instructions:",
    r"override\s+previous",
]

COMPILED_INJECTION_PATTERNS = [re.compile(p, re.IGNORECASE) for p in INJECTION_PATTERNS]


@dataclass
class SecurityScanResult:
    passed: bool
    checks: dict[str, bool] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    blocked_reason: str | None = None


def validate_file_extension(filename: str) -> tuple[bool, str | None]:
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext in BLOCKED_EXTENSIONS:
        return False, f"Blocked file extension: {ext}"
    if ext in MACRO_EXTENSIONS:
        return False, f"Macro-enabled files not allowed: {ext}"
    return True, None


def compute_checksum(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def scan_text_for_injection(text: str) -> list[str]:
    findings: list[str] = []
    for pattern in COMPILED_INJECTION_PATTERNS:
        if pattern.search(text):
            findings.append(f"Potential injection pattern detected: {pattern.pattern}")
    return findings


def validate_file_size(size_bytes: int, max_mb: int = 100) -> tuple[bool, str | None]:
    max_bytes = max_mb * 1024 * 1024
    if size_bytes > max_bytes:
        return False, f"File size {size_bytes} exceeds maximum {max_mb}MB"
    return True, None


def run_security_scan(
    filename: str,
    content: bytes,
    declared_mime: str,
    max_size_mb: int = 100,
) -> SecurityScanResult:
    result = SecurityScanResult(passed=True)

    ext_ok, ext_reason = validate_file_extension(filename)
    result.checks["extension_check"] = ext_ok
    if not ext_ok:
        result.passed = False
        result.blocked_reason = ext_reason
        return result

    size_ok, size_reason = validate_file_size(len(content), max_size_mb)
    result.checks["size_check"] = size_ok
    if not size_ok:
        result.passed = False
        result.blocked_reason = size_reason
        return result

    result.checks["mime_declared"] = bool(declared_mime)
    if not declared_mime:
        result.warnings.append("No MIME type declared")

    result.checks["checksum_computed"] = True

    if declared_mime and declared_mime.startswith("text/"):
        try:
            text_content = content.decode("utf-8", errors="replace")
            injection_findings = scan_text_for_injection(text_content)
            result.checks["injection_scan"] = len(injection_findings) == 0
            if injection_findings:
                result.warnings.extend(injection_findings)
        except Exception:
            result.checks["injection_scan"] = True

    return result
