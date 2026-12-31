CREATE TABLE IF NOT EXISTS cloud_billing (
    "Resource ID" TEXT,
    "Service Name" TEXT,
    "Usage Quantity" REAL,
    "Usage Unit" TEXT,
    "Region / Zone" TEXT,
    "CPU Utilization (%)" REAL,
    "Memory Utilization (%)" REAL,
    "Network Inbound Data (Bytes)" INTEGER,
    "Network Outbound Data (Bytes)" INTEGER,
    "Usage Start Date" TEXT,
    "Usage End Date" TEXT,
    "Cost per Quantity ($)" REAL,
    "Unrounded Cost ($)" REAL,
    "Rounded Cost ($)" INTEGER,
    "Total Cost (INR)" INTEGER
);