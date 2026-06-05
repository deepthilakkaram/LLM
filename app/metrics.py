try:
    from prometheus_client import Counter, Gauge, Histogram
except ModuleNotFoundError:
    class _NoopMetric:
        def labels(self, **_labels):
            return self

        def inc(self, _amount=1):
            return None

        def set(self, _value):
            return None

        def observe(self, _value):
            return None

    def Counter(*_args, **_kwargs):
        return _NoopMetric()

    def Gauge(*_args, **_kwargs):
        return _NoopMetric()

    def Histogram(*_args, **_kwargs):
        return _NoopMetric()

# ---------------- REQUESTS ----------------
REQUEST_COUNT = Counter(
    "llm_requests_total",
    "Total LLM Requests",
    ["tenant_id", "endpoint"]
)

# ---------------- ERRORS ----------------
ERROR_COUNT = Counter(
    "llm_errors_total",
    "Total Errors",
    ["provider"]
)

# ---------------- PROVIDERS ----------------
PROVIDER_USAGE = Counter(
    "llm_provider_usage_total",
    "Total successful LLM requests by provider",
    ["provider"]
)

PROVIDER_HEALTH = Gauge(
    "llm_provider_health",
    "Provider health status. 1 means healthy, 0 means failing",
    ["provider"]
)

# ---------------- TOKENS ----------------
TOKEN_USAGE = Counter(
    "llm_tokens_total",
    "Total Tokens Used",
    ["tenant_id"]
)

# ---------------- COST ----------------
COST_USAGE = Counter(
    "llm_cost_usage",
    "Total Cost in USD",
    ["tenant_id"]
)

# ---------------- LATENCY ----------------
LATENCY = Histogram(
    "llm_latency_seconds",
    "Latency",
    ["provider"]
)
