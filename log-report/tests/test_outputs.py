import json
from pathlib import Path


REPORT = Path("/app/report.json")


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT.exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert REPORT.stat().st_size > 0, "report.json is empty"


def test_report_contents():
    """The report contains the correct summary for access.log."""
    with REPORT.open() as report:
        data = json.load(report)

    assert data == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }
