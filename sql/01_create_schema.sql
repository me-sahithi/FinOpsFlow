
PRAGMA foreign_keys = ON;

-- 1. Staging table
CREATE TABLE IF NOT EXISTS staging_cloud_billing (
    resource_id TEXT,
    service_name TEXT,
    usage_quantity REAL,
    usage_unit TEXT,
    region_zone TEXT,
    cpu_utilization REAL,
    memory_utilization REAL,
    network_inbound_bytes REAL,
    network_outbound_bytes REAL,
    usage_start_date TEXT,
    usage_end_date TEXT,
    cost_per_quantity REAL,
    unrounded_cost REAL,
    rounded_cost REAL,
    total_cost_inr REAL,
    duration_hours REAL,
    usage_month TEXT,
    spans_months INTEGER
);

-- 2. Service dimension
CREATE TABLE IF NOT EXISTS dim_service (
    service_id INTEGER PRIMARY KEY,
    service_name TEXT NOT NULL UNIQUE
);

-- 3. Resource dimension
CREATE TABLE IF NOT EXISTS dim_resource (
    resource_key INTEGER PRIMARY KEY,
    resource_id TEXT NOT NULL UNIQUE
);

-- 4. Month dimension
CREATE TABLE IF NOT EXISTS dim_month (
    month_key TEXT PRIMARY KEY,
    year INTEGER NOT NULL,
    month_number INTEGER NOT NULL,
    month_name TEXT NOT NULL
);

-- 5. Billing fact table
CREATE TABLE IF NOT EXISTS fact_cloud_billing (
    usage_id INTEGER PRIMARY KEY,
    service_id INTEGER NOT NULL,
    resource_key INTEGER NOT NULL,
    month_key TEXT NOT NULL,
    usage_quantity REAL,
    usage_unit TEXT,
    region_zone TEXT,
    cpu_utilization REAL,
    memory_utilization REAL,
    network_inbound_bytes REAL,
    network_outbound_bytes REAL,
    usage_start_date TEXT,
    usage_end_date TEXT,
    cost_per_quantity REAL,
    unrounded_cost REAL,
    rounded_cost REAL,
    total_cost_inr REAL,
    duration_hours REAL,
    spans_months INTEGER,

    FOREIGN KEY (service_id) REFERENCES dim_service(service_id),
    FOREIGN KEY (resource_key) REFERENCES dim_resource(resource_key),
    FOREIGN KEY (month_key) REFERENCES dim_month(month_key)
);
