package canary

default allow = false

allow {
    input.error_rate <= data.thresholds.error_rate
    input.p99_latency_ms <= data.thresholds.p99_latency_ms
}

message := "Canary healthy" {
    allow
}

message := "Canary unhealthy" {
    not allow
}
