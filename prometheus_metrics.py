from prometheus_client import Counter, Histogram

REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total API requests"
)

REQUEST_LATENCY = Histogram(
    "api_request_duration_seconds",
    "API latency"
)