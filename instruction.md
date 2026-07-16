An Apache-style access log sits at /app/access.log. Read it, summarize the traffic,
and write a JSON report to /app/report.json.

The report must be a single JSON object with exactly these keys:

- "total_requests": the total number of request lines in the log (integer)
- "unique_ips": the number of distinct client IP addresses (integer)
- "top_path": the request path requested most often, e.g. "/index.html" (string)

Success criteria:

1. /app/report.json exists and holds "total_requests" equal to the number of
   request lines in the log.
2. It holds "unique_ips" equal to the count of distinct client IP addresses.
3. It holds "top_path" set to the single most frequently requested path.
