import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")

PATH_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ')


def _expected():
    """Recompute the ground truth directly from the access log."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG_PATH) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = PATH_RE.search(line)
            if m:
                paths[m.group(1)] += 1
    top_count = paths.most_common(1)[0][1]
    top_paths = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_paths


def _load_report():
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    assert REPORT_PATH.stat().st_size > 0, "report.json is empty"
    with open(REPORT_PATH) as f:
        return json.load(f)


def test_report_has_required_fields():
    report = _load_report()
    for field in ("total_requests", "unique_ips", "top_path"):
        assert field in report, f"report.json is missing required field '{field}'"


def test_total_requests_correct():
    expected_total, _, _ = _expected()
    report = _load_report()
    assert report["total_requests"] == expected_total, (
        f"total_requests={report['total_requests']!r}, expected {expected_total}"
    )


def test_unique_ips_correct():
    _, expected_unique_ips, _ = _expected()
    report = _load_report()
    assert report["unique_ips"] == expected_unique_ips, (
        f"unique_ips={report['unique_ips']!r}, expected {expected_unique_ips}"
    )


def test_top_path_correct():
    _, _, expected_top_paths = _expected()
    report = _load_report()
    assert report["top_path"] in expected_top_paths, (
        f"top_path={report['top_path']!r}, expected one of {sorted(expected_top_paths)}"
    )
