package infra

default allow = false

allow {
    input.disk_free_gb >= data.thresholds.disk_free_gb
    input.cpu_load <= data.thresholds.cpu_load
}

message := "Infrastructure policy passed" {
    allow
}

message := "Infrastructure policy failed" {
    not allow
}
