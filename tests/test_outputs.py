import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    assert REPORT.exists(), "no report.json found at /app/report.json"
    assert REPORT.stat().st_size > 0, "report.json is empty"
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Criterion 1: total_requests equals the number of request lines (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 2: unique_ips equals the number of distinct client IPs (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 3: top_path is the most frequently requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html"
