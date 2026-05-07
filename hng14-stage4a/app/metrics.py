from prometheus_client import Counter, Histogram, Gauge


http_requests_total = Counter(
    "http_requests_total",
    "Total HTTP Requests",
    ["method", "path", "status_code"]
)


http_request_duration_seconds = Histogram(
    "http_request_duration_seconds",
    "HTTP Request Duration"
)


app_uptime_seconds = Gauge(
    "app_uptime_seconds",
    "Application uptime"
)


app_mode = Gauge(
    "app_mode",
    "Application mode"
)


chaos_active = Gauge(
    "chaos_active",
    "Chaos state"
)
