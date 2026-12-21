-- FinOpsFlow: Simulated Business Table
-- All business information is hypothetical.

CREATE TABLE IF NOT EXISTS simulated_business (
    business_id TEXT PRIMARY KEY,
    resource_id TEXT NOT NULL,
    department TEXT NOT NULL,
    business_unit TEXT NOT NULL,
    environment TEXT NOT NULL,
    owner_team TEXT NOT NULL,
    cost_center TEXT NOT NULL,
    allocation_percentage REAL NOT NULL
        CHECK (allocation_percentage >= 0 AND allocation_percentage <= 100),
    data_label TEXT NOT NULL
        CHECK (data_label = 'SIMULATED'),
    FOREIGN KEY (resource_id)
        REFERENCES dim_resource(resource_id)
);

CREATE INDEX IF NOT EXISTS idx_simulated_business_resource
ON simulated_business(resource_id);