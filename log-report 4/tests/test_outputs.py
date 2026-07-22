import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_format_and_keys():
    """Success criterion 1: the required path contains one JSON object with exactly the required keys."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_request_and_client_counts():
    """Success criterion 2: total_requests and unique_ips match the supplied access log."""
    report = load_report()
    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"
