# SQL schema and validation notes

Suggested SQL types are based on the observed CSV fields and values. Adjust precision/length to the target database and operational requirements. The dataset contains no nulls, but NOT NULL is a design choice rather than proof that future imports cannot contain nulls.

| Column | Suggested SQL type | Notes |
|---|---|---|
| Resource ID | VARCHAR(32) | Identifier; preserve as text. |
| Service Name | VARCHAR(100) | Category/name. |
| Usage Quantity | DECIMAL(18,4) | Numeric quantity; observed minimum/maximum: 1.0000 / 1699.0000. |
| Usage Unit | VARCHAR(30) | Unit label. |
| Region / Zone | VARCHAR(50) | Region identifier. |
| CPU Utilization (%) | DECIMAL(5,2) | Enforce 0–100. |
| Memory Utilization (%) | DECIMAL(5,2) | Enforce 0–100. |
| Network Inbound Data (Bytes) | DECIMAL(20,0) | Large byte count. |
| Network Outbound Data (Bytes) | DECIMAL(20,0) | Large byte count. |
| Usage Start Date | DATETIME | Parse from source timestamp. |
| Usage End Date | DATETIME | Parse from source timestamp. |
| Cost per Quantity ($) | DECIMAL(12,4) | Unit price. |
| Unrounded Cost ($) | DECIMAL(18,6) | Exact formula check target. |
| Rounded Cost ($) | BIGINT | Whole-dollar amount. |
| Total Cost (INR) | BIGINT | Whole-rupee amount. |

## Suggested constraints / checks
- `Usage Quantity >= 0` if negative adjustments are not valid in the business process.
- CPU and memory utilization each between 0 and 100.
- `Cost per Quantity ($) >= 0` if negative credits/prices are not valid.
- Validate `Unrounded Cost ($)` against `Usage Quantity * Cost per Quantity ($)` with a $0.01 tolerance during ingestion.
- Keep date columns as timestamp types, not VARCHAR, after validating their formats.
- No observed nulls were present in the supplied file; choose NOT NULL based on application requirements.
