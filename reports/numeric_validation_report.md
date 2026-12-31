# FinOpsFlow ? Secondary Numeric Validation Cross-Check Report

**Dataset:** `master_v0.1.csv`  
**Validation notebook:** `07_numeric_validation.ipynb`  
**Records checked:** 124,275  
**Numeric columns checked:** 10

## 1. Objective

To independently cross-check numeric fields in the master dataset and document missing values, negative values, invalid utilisation percentages, cost inconsistencies, and duration calculation issues. This is a secondary cross-check, not Member 2's canonical validation deliverable.

## 2. Numeric Summary

All 10 original numeric columns contain 124,275 records.

- Usage Quantity: 1 to 1,699
- CPU Utilization: 0% to 100%
- Memory Utilization: 0% to 100%
- Network Inbound Data: positive values
- Network Outbound Data: positive values
- Cost per Quantity: positive values
- Unrounded Cost: positive values
- Rounded Cost: 0 to 13,991
- Total Cost (INR): 0 to 1,161,253
- Duration: 1 to 2,179 hours

## 3. Missing and Negative Value Checks

- Missing values in original numeric columns: 0
- Negative values across numeric columns: 0

**Result:** Passed.

## 4. Zero-Value Investigation

- CPU utilisation zero values: 11
- Memory utilisation zero values: 3
- Rounded Cost zero values: 13
- Total Cost (INR) zero values: 13

The 13 zero-cost records have positive unrounded costs below $0.50. Their rounded USD cost and INR cost are zero. These are rounding outcomes rather than missing values.

## 5. Cost Validation

### USD rounding

Two records differ from pandas' round-half-to-even calculation:

- Row 37064: unrounded cost $3,613.50; stored rounded cost $3,613.
- Row 109287: unrounded cost $3,838.50; stored rounded cost $3,839.

Further investigation using conventional half-up rounding found that row 37064 is the only one of these two that differs from that method. The results suggest that the source data may use different rounding conventions.

These records are documented for review. Original values were not modified.

## 6. CPU and Memory Validation

- CPU values below 0: 0
- CPU values above 100: 0
- Memory values below 0: 0
- Memory values above 100: 0

**Result:** Passed.

## 7. Network Usage Validation

- Negative inbound values: 0
- Zero inbound values: 0
- Negative outbound values: 0
- Zero outbound values: 0

**Result:** Passed.

## 8. Duration Validation

- Zero durations: 0
- Negative durations: 0
- Duration mismatches against start and end dates: 0

**Result:** Passed.

## 9. Overall Conclusion

A secondary numeric validation cross-check was completed on all 124,275 records in the master dataset. Member 2's canonical numeric validation remains a separate deliverable.

The checks found no missing or negative numeric values. CPU and memory utilisation, network usage, and duration calculations passed validation. INR conversion consistently follows the rounded USD cost multiplied by 83.

Two records differ from pandas' round-half-to-even calculation. One of these also differs from conventional half-up rounding. The source rounding policy should be confirmed before classifying either record as an error.

The original master dataset was preserved without modification.

**Secondary cross-check status:** Completed, with two documented rounding inconsistencies. This does not mark the canonical M2 validation as complete.
