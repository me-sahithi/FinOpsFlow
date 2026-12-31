-- IMPORTANT: Run this script only once after creating and loading a fresh database.
-- Do not rerun against populated tables; duplicate keys may cause the transaction to fail.


PRAGMA foreign_keys = ON;

BEGIN TRANSACTION;

-- Convert imported True/False values into integer 1/0
UPDATE staging_cloud_billing
SET spans_months = CASE
    WHEN LOWER(CAST(spans_months AS TEXT)) = 'true' THEN 1
    WHEN LOWER(CAST(spans_months AS TEXT)) = 'false' THEN 0
    ELSE CAST(spans_months AS INTEGER)
END;


-- 1. Populate service dimension
INSERT INTO dim_service (service_name)
SELECT DISTINCT service_name
FROM staging_cloud_billing
WHERE service_name IS NOT NULL
ORDER BY service_name;

-- 2. Populate resource dimension
INSERT INTO dim_resource (resource_id)
SELECT DISTINCT resource_id
FROM staging_cloud_billing
WHERE resource_id IS NOT NULL
ORDER BY resource_id;

-- 3. Populate month dimension
INSERT INTO dim_month (
    month_key,
    year,
    month_number,
    month_name
)
SELECT DISTINCT
    usage_month,
    CAST(substr(usage_month, 1, 4) AS INTEGER),
    CAST(substr(usage_month, 6, 2) AS INTEGER),
    CASE substr(usage_month, 6, 2)
        WHEN '01' THEN 'January'
        WHEN '02' THEN 'February'
        WHEN '03' THEN 'March'
        WHEN '04' THEN 'April'
        WHEN '05' THEN 'May'
        WHEN '06' THEN 'June'
        WHEN '07' THEN 'July'
        WHEN '08' THEN 'August'
        WHEN '09' THEN 'September'
        WHEN '10' THEN 'October'
        WHEN '11' THEN 'November'
        WHEN '12' THEN 'December'
    END
FROM staging_cloud_billing
WHERE usage_month IS NOT NULL
ORDER BY usage_month;

-- 4. Populate billing fact table
INSERT INTO fact_cloud_billing (
    usage_id,
    service_id,
    resource_key,
    month_key,
    usage_quantity,
    usage_unit,
    region_zone,
    cpu_utilization,
    memory_utilization,
    network_inbound_bytes,
    network_outbound_bytes,
    usage_start_date,
    usage_end_date,
    cost_per_quantity,
    unrounded_cost,
    rounded_cost,
    total_cost_inr,
    duration_hours,
    spans_months
)
SELECT
    st.rowid,
    ds.service_id,
    dr.resource_key,
    st.usage_month,
    st.usage_quantity,
    st.usage_unit,
    st.region_zone,
    st.cpu_utilization,
    st.memory_utilization,
    st.network_inbound_bytes,
    st.network_outbound_bytes,
    st.usage_start_date,
    st.usage_end_date,
    st.cost_per_quantity,
    st.unrounded_cost,
    st.rounded_cost,
    st.total_cost_inr,
    st.duration_hours,
    st.spans_months
FROM staging_cloud_billing st
JOIN dim_service ds
    ON st.service_name = ds.service_name
JOIN dim_resource dr
    ON st.resource_id = dr.resource_id
JOIN dim_month dm
    ON st.usage_month = dm.month_key;

COMMIT;
