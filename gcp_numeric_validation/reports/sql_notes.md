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


## Additional validation rules and observed results

### Date order
- Require `Usage End Date >= Usage Start Date` for each usage record.
- Parse both values as `DATETIME`/`TIMESTAMP` before comparing; reject or quarantine unparseable timestamps.
- Observed parse failures: 0; observed rows with end before start: 0.
- Example check: `CHECK (usage_end_date >= usage_start_date)` where supported and where both values are non-null.

### Negative quantities and unit prices
- Observed negative `Usage Quantity` values: 0; observed negative `Cost per Quantity ($)` values: 0. None were present in this dataset.
- Do not assume negatives are always invalid in future billing feeds: negative quantities or amounts can encode credits, refunds, reversals, or corrections. Preserve and classify legitimate adjustment records. If the source contract explicitly defines this as usage charges only, flag negatives for manual review or quarantine rather than silently changing their sign or deleting them.
- Only enforce `CHECK (usage_quantity >= 0)` and `CHECK (cost_per_quantity_usd >= 0)` if the business/source contract excludes adjustment rows.

### Rounded cost and zero amounts
- Compare `Rounded Cost ($)` with `Unrounded Cost ($)` rounded to the nearest whole dollar. The observed mismatch count is 2 of 124,275. The two mismatches are exact .50 ties and reflect a tie-breaking convention difference; agree the rounding mode with the upstream billing system before enforcing a strict database constraint.
- 13 rows have both `Rounded Cost ($)` and `Total Cost (INR)` equal to zero. Their unrounded USD amounts range from $0.1382 to $0.4893, below $0.50, so the zeros are consistent with whole-dollar rounding.
## Actual SQLite Implementation

The project uses SQLite with a table named `cloud_billing`.

The implemented data types are:

- TEXT: Resource ID, Service Name, Usage Unit, Region / Zone, Usage Start Date and Usage End Date.
- REAL: Usage Quantity, CPU Utilization, Memory Utilization, Cost per Quantity and Unrounded Cost.
- INTEGER: Network Inbound Data, Network Outbound Data, Rounded Cost and Total Cost.

The SQLite loader performs the following validations:

1. Checks that the expected row count is 124,275.
2. Checks that the expected unrounded cost total is $176,460,601.38.
3. Raises an error if either validation fails.
4. Exits with a non-zero status code when validation fails.

The database validation completed successfully with matching row counts and total costs.
