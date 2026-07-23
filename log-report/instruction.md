There is an Apache-style access log at `/app/access.log`. Analyze every non-empty log entry and write a JSON report to `/app/report.json`.

The report must contain exactly these fields: `total_requests` (the number of log entries), `unique_ips` (the number of distinct client IP addresses), and `top_path` (the most frequently requested URL path). Count requests for any standard HTTP method and use the path from the request line, excluding the query string only if one is present. If paths tie, choose the lexicographically smallest path.

Success criteria:

1. Create `/app/report.json`.
2. Write valid JSON containing `total_requests`, `unique_ips`, and `top_path`.
3. Calculate all three values from `/app/access.log` rather than hard-coding the sample data.
