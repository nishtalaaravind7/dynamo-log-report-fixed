import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_success_criterion_1_report_schema():
    """Success criterion 1: report.json is valid JSON with exactly the required keys."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"
    report = load_report()
    assert type(report) is dict, "report.json must contain a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_2_total_requests():
    """Success criterion 2: total_requests contains the correct request count."""
    value = load_report()["total_requests"]
    assert type(value) is int, "total_requests must be an integer"
    assert value == 6, "total_requests must equal 6"


def test_success_criterion_3_unique_ips():
    """Success criterion 3: unique_ips contains the correct distinct-client count."""
    value = load_report()["unique_ips"]
    assert type(value) is int, "unique_ips must be an integer"
    assert value == 3, "unique_ips must equal 3"


def test_success_criterion_4_top_path():
    """Success criterion 4: top_path contains the most frequently requested path."""
    value = load_report()["top_path"]
    assert type(value) is str, "top_path must be a string"
    assert value == "/index.html", "top_path must equal /index.html"