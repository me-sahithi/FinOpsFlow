
-- GCP Cloud Billing Cost Database Schema

CREATE TABLE IF NOT EXISTS cloud_billing (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    "Resource ID" TEXT,
    "Service Name" TEXT,
    "Usage Quantity" REAL,
    "Usage Unit" TEXT,
    "Region / Zone" TEXT,
    "CPU Utilization (%)" REAL,
    "Memory Utilization (%)" REAL,
    "Network Inbound Data (Bytes)" REAL,
    "Network Outbound Data (Bytes)" REAL,
    "Usage Start Date" TEXT,
    "Usage End Date" TEXT,
    "Cost per Quantity ($)" REAL,
    "Unrounded Cost ($)" REAL,
    "Rounded Cost ($)" REAL,
    "Total Cost (INR)" REAL
);
