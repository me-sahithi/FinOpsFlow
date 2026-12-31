-- FinOpsFlow: Staging CSV Import
-- Run from the project root directory.
-- Requires a fresh database with 01_create_schema.sql already executed.
-- Do not run against an already populated staging table.

.mode csv
.import --skip 1 data/master_v0.1.csv staging_cloud_billing