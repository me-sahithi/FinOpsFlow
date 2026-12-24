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

-- 3. Validate resource allocation totals
SELECT
    resource_id,
    ROUND(SUM(allocation_percentage), 2) AS total_allocation
FROM simulated_business
GROUP BY resource_id
HAVING ABS(SUM(allocation_percentage) - 100) > 0.01;

-- 4. Validate one department per cost centre
SELECT
    cost_center,
    COUNT(DISTINCT department) AS department_count
FROM simulated_business
GROUP BY cost_center
HAVING COUNT(DISTINCT department) > 1;

-- 5. Calculate allocated cloud cost by department
SELECT
    sb.department,
    ROUND(
        SUM(f.unrounded_cost * sb.allocation_percentage / 100.0),
        2
    ) AS allocated_cost_usd
FROM simulated_business sb
JOIN dim_resource dr
    ON sb.resource_id = dr.resource_id
JOIN fact_cloud_billing f
    ON dr.resource_key = f.resource_key
GROUP BY sb.department
ORDER BY allocated_cost_usd DESC;