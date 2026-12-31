# FinOpsFlow - Simulation Assumptions

## 1. HIGH_COST Anomaly Detection

HIGH_COST anomalies are identified by comparing each resource's unrounded cost with the average cost of its respective service.

### Calculation Method

- Grouping: Service Name
- Mean: Service-wise average unrounded cost.
- Standard Deviation: Sample Standard Deviation.
- DDof: 1 (Pandas default).
- Z-score threshold: 4.

### Formula

**Service Mean:**

Mean = Average cost of all records within the same service.

**Service Standard Deviation:**

Sample Standard Deviation is calculated using `ddof=1`.

**High-Cost Threshold:**

Threshold = Service Mean + (4 × Service Standard Deviation)

**Z-score:**

Z-score = (Record Cost - Service Mean) / Service Standard Deviation

### Strict Threshold Rule

A record is classified as HIGH_COST only when:

`Unrounded Cost > Service Mean + (4 × Service Standard Deviation)`

The comparison uses a strict greater-than (>) condition.

Z-scores are not rounded before anomaly classification.

### Sensitivity Analysis

Three approaches were compared:

1. Sample Standard Deviation (ddof=1), exact Z-score.
2. Population Standard Deviation (ddof=0), exact Z-score.
3. Sample Standard Deviation (ddof=1), Z-score rounded to two decimal places.

The final methodology uses Sample Standard Deviation (ddof=1) and the exact Z-score without rounding.

## 2. Other Anomaly Detection Assumptions

| Anomaly Type | Detection Rule |
|---|---|
| ZERO_COST | Rounded Cost = $0 |
| HIGH_COST | Cost above service mean + 4 × sample standard deviation |
| LONG_WINDOW | Usage duration greater than 1,000 hours |
| UTIL_EXTREME | CPU or Memory utilization exactly 0% or 100% |

## 3. Savings Scenario Assumptions

The savings scenarios are hypothetical estimates, not actual savings.

| Scenario | Assumed Savings Rate |
|---|---:|
| Low | 20% |
| Base | 30% |
| High | 50% |

These percentages are assumptions used for financial simulation and are not based on actual realized savings or external benchmarks.

The primary savings analysis focuses on six hours-based services:

- App Engine
- Cloud Dataflow
- Cloud Dataproc
- Cloud SQL
- Cloud Spanner
- Compute Engine

## 4. Important Limitations

- The dataset contains simulated cloud billing records.
- Anomaly detection identifies unusual billing patterns, not confirmed billing errors.
- Savings figures represent hypothetical opportunities, not guaranteed cost reductions.
- Service-wise comparisons are used to account for differences in normal cost levels across services.

## 5. HIGH_COST Anomaly Distribution

The analysis identified 358 HIGH_COST records across six services.

| Service | Usage Unit | HIGH_COST Records |
|---|---|---:|
| Cloud SQL | Hours | 79 |
| Cloud Spanner | Hours | 72 |
| App Engine | Hours | 60 |
| Cloud Dataflow | Hours | 54 |
| Compute Engine | Hours | 50 |
| Cloud Dataproc | Hours | 43 |
| **Total** | **Hours** | **358** |

### Key Findings

- All 358 HIGH_COST records belong to six Hours-based services.
- No HIGH_COST records were identified in the remaining services.
- The anomaly detection rule was applied without restricting the analysis to these six services.
- This is an observed result of the dataset, not a predefined filtering condition.

### Interpretation

The HIGH_COST anomalies were concentrated in six Hours-based services. This finding describes the observed dataset and does not establish that these services inherently have higher anomaly risk.






## 6. Business Unit Economics Assumptions

### Low-Utilization Screening

A record is classified as a low-utilization candidate when both conditions are satisfied:

- CPU Utilization (%) < 20%
- Memory Utilization (%) < 20%

Both conditions must be true simultaneously.

This screening identifies potential optimization candidates. Low utilization does not automatically indicate wasted resources.

### Cost per Usage Unit

Service-level cost per usage unit is calculated using:

Cost per Unit = Total Unrounded Cost / Total Usage Quantity

The calculation is performed by grouping records by Service Name and Usage Unit.

This weighted calculation uses total service cost divided by total usage, rather than averaging individual record-level rates.

### Eligible Savings Scope

The low-utilization savings analysis is restricted to these six Hours-based services:

- App Engine
- Cloud Dataflow
- Cloud Dataproc
- Cloud SQL
- Cloud Spanner
- Compute Engine

Potential savings scenarios of 20%, 30%, and 50% are applied only to the eligible cost of these records.
