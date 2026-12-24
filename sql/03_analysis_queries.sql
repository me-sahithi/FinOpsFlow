
-- 1. Total cloud cost
SELECT
    ROUND(SUM(unrounded_cost), 2) AS total_cloud_cost
FROM fact_cloud_billing;

-- 2. Cost by cloud service
SELECT
    ds.service_name,
    ROUND(SUM(f.unrounded_cost), 2) AS total_cost
FROM fact_cloud_billing f
JOIN dim_service ds
    ON f.service_id = ds.service_id
GROUP BY ds.service_name
ORDER BY total_cost DESC;

-- 3. Cost by region
SELECT
    region_zone,
    ROUND(SUM(unrounded_cost), 2) AS total_cost
FROM fact_cloud_billing
GROUP BY region_zone
ORDER BY total_cost DESC;

-- 4. Monthly cloud cost
SELECT
    dm.month_key,
    dm.month_name,
    dm.year,
    ROUND(SUM(f.unrounded_cost), 2) AS total_cost
FROM fact_cloud_billing f
JOIN dim_month dm
    ON f.month_key = dm.month_key
GROUP BY dm.month_key, dm.month_name, dm.year
ORDER BY dm.month_key;

-- 5. Top 10 expensive resources
SELECT
    dr.resource_id,
    ROUND(SUM(f.unrounded_cost), 2) AS total_cost
FROM fact_cloud_billing f
JOIN dim_resource dr
    ON f.resource_key = dr.resource_key
GROUP BY dr.resource_id
ORDER BY total_cost DESC
LIMIT 10;

-- 6. Low CPU and Memory Utilisation Records
SELECT
    COUNT(*) AS low_utilisation_records,
    ROUND(SUM(unrounded_cost), 2) AS associated_cost
FROM fact_cloud_billing
WHERE cpu_utilization < 20
  AND memory_utilization < 20;

-- 7. Average CPU and memory utilization
SELECT
    ROUND(AVG(cpu_utilization), 2) AS average_cpu,
    ROUND(AVG(memory_utilization), 2) AS average_memory
FROM fact_cloud_billing;

-- 8. Cost by service and region
SELECT
    ds.service_name,
    f.region_zone,
    ROUND(SUM(f.unrounded_cost), 2) AS total_cost
FROM fact_cloud_billing f
JOIN dim_service ds
    ON f.service_id = ds.service_id
GROUP BY ds.service_name, f.region_zone
ORDER BY total_cost DESC;

-- 9. Overall record count
SELECT
    COUNT(*) AS total_billing_records
FROM fact_cloud_billing;

-- 10. Monthly record count
SELECT
    dm.month_key,
    COUNT(*) AS billing_records
FROM fact_cloud_billing f
JOIN dim_month dm
    ON f.month_key = dm.month_key
GROUP BY dm.month_key
ORDER BY dm.month_key;
