There is an Apache-style access log at `/app/access.log`. Parse it and write a
JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these fields:

1. `total_requests` (integer) — the total number of non-blank log lines.
2. `unique_ips` (integer) — the number of distinct client IP addresses
   (the first whitespace-separated token on each line).
3. `top_path` (string) — the request path (e.g. `/index.html`) that appears
   most often across all requests. If there is a tie, any one of the
   tied paths is acceptable.

Your solution is complete when `/app/report.json` exists and contains all
three fields with values that match what can be computed directly from
`/app/access.log`.
