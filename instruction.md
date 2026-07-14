# Apache Access Log Summary

An Apache-style access log is available at `/app/access.log`. Analyze the log and create `/app/report.json`.

## Success criteria

1. `/app/report.json` must exist, contain a valid JSON object, and contain exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` must be an integer equal to the number of nonempty request records in `/app/access.log`.
3. `unique_ips` must be an integer equal to the number of distinct client IP addresses. The client IP is the first whitespace-delimited field of each request record.
4. `top_path` must be a string containing the request path that occurs most frequently in the log. The path is the value following the HTTP method in the quoted request field.