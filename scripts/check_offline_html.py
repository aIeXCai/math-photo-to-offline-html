#!/usr/bin/env python3
"""Check obvious external dependencies in a single-file classroom HTML."""
import re
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 2:
        print("用法: python3 check_offline_html.py <课件.html>")
        return 2
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")
    checks = {
        "HTML 文档": bool(re.search(r"<!doctype\s+html", text, re.I)),
        "内联样式": bool(re.search(r"<style\b", text, re.I)),
        "内联脚本": bool(re.search(r"<script(?:\s|>)", text, re.I)),
        "无外部 URL": not bool(re.search(r"(?:https?:)?//", text, re.I)),
        "无外部资源属性": not bool(re.search(r"<(?:script|link|img|iframe)\b[^>]*(?:src|href)\s*=", text, re.I)),
        "无网络 API": not bool(re.search(r"\b(?:fetch|XMLHttpRequest|WebSocket)\s*\(", text)),
        "无 CSS 导入": "@import" not in text,
    }
    for name, passed in checks.items():
        print(f"{'通过' if passed else '失败'}  {name}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
