"""
04_data_quality_anomaly_utilisation.py
FinOpsFlow - data quality, anomaly flags, low utilisation and savings ESTIMATES.

This is the same code as the notebook 04_data_quality_anomaly_utilisation.ipynb.

How to run
  1. Put FinOpsFlow_Project_Data_-Backup.csv (or data.csv) in the same folder as this file.
  2. pip install pandas numpy openpyxl
  3. python 04_data_quality_anomaly_utilisation.py
  Output tables are saved in ./outputs/summary_tables (9 CSV files) and ./outputs/04_summary_tables.xlsx

All savings are ESTIMATES based on assumed percentages, not actual savings.
"""

import os, hashlib
import numpy as np
import pandas as pd

pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 40)
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

# ---------- Paths ----------
CANDIDATES = [
    "/mnt/user-data/uploads/FinOpsFlow_Project_Data_-Backup.csv",
    "FinOpsFlow_Project_Data_-Backup.csv",
    "/mnt/user-data/uploads/data.csv",
    "data.csv",
]
DATA_PATH = next(p for p in CANDIDATES if os.path.exists(p))
OUT_DIR = "/mnt/user-data/outputs" if os.path.isdir("/mnt/user-data/outputs") else "outputs"
TABLE_DIR = os.path.join(OUT_DIR, "summary_tables")
os.makedirs(TABLE_DIR, exist_ok=True)

# ---------- Rule parameters (assumptions - the group can change these) ----------
Z_MULT          = 4       # HIGH_COST: cost > service mean + 4 x service std
LONG_HOURS      = 1000    # LONG_WINDOW: window longer than 1,000 hours
LOW_UTIL        = 20      # low utilisation: CPU and Memory both below 20%
VERY_LOW_UTIL   = 10      # very low: CPU and Memory both below 10%
COST_TOL_ABS    = 0.01    # tolerance for Cost = Quantity x Rate (1 cent)
SAVING_RATES    = {"Low": 0.20, "Base": 0.30, "High": 0.50}   # ASSUMED, not from any source
EXPECTED_HOURS_SERVICES = ["App Engine", "Cloud Dataflow", "Cloud Dataproc",
                           "Cloud SQL", "Cloud Spanner", "Compute Engine"]

# ---------- Column names ----------
RES, SVC, QTY, UNIT, REG = "Resource ID", "Service Name", "Usage Quantity", "Usage Unit", "Region / Zone"
CPU, MEM = "CPU Utilization (%)", "Memory Utilization (%)"
NIN, NOUT = "Network Inbound Data (Bytes)", "Network Outbound Data (Bytes)"
START, END = "Usage Start Date", "Usage End Date"
RATE, COST, RCOST, INR = "Cost per Quantity ($)", "Unrounded Cost ($)", "Rounded Cost ($)", "Total Cost (INR)"

print("Data file :", DATA_PATH)
print("Output dir:", TABLE_DIR)


# ======================================================================
# 1. Load the data
# ======================================================================
df = pd.read_csv(DATA_PATH, parse_dates=[START, END])
df.insert(0, "Row No. (in CSV)", np.arange(2, len(df) + 2))   # header is row 1 in the CSV file
print("Shape (rows, columns):", (len(df), df.shape[1] - 1))

def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

print("MD5 of this file:", md5(DATA_PATH))
for other in ["/mnt/user-data/uploads/data.csv", "data.csv"]:
    if os.path.exists(other) and os.path.abspath(other) != os.path.abspath(DATA_PATH):
        print(f"Identical to {other}? ->", md5(other) == md5(DATA_PATH))
print(df.head(3).to_string())


# ======================================================================
# 2. Data quality checks (missing values, duplicates, Cost = Quantity x Rate)
# ======================================================================
checks = []
def add(check, result, status, note=""):
    checks.append({"Check": check, "Result": result, "Status": status, "Note": note})

data_cols = [c for c in df.columns if c != "Row No. (in CSV)"]

# --- Missing values
n_missing = int(df[data_cols].isna().sum().sum())
add("Missing (blank) values", f"{n_missing:,}", "PASS" if n_missing == 0 else "FAIL")

# --- Duplicates
n_full_dup = int(df.duplicated(subset=data_cols).sum())
n_key_dup  = int(df.duplicated(subset=[RES, START, END]).sum())
add("Full duplicate rows", f"{n_full_dup:,}", "PASS" if n_full_dup == 0 else "FAIL")
add("Duplicate on Resource ID + Start + End", f"{n_key_dup:,}", "PASS" if n_key_dup == 0 else "FAIL")

# --- Overlapping billing windows for the same resource
d = df.sort_values([RES, START])
prev_end = d.groupby(RES)[END].shift()
n_overlap = int((d[START] < prev_end).sum())
add("Overlapping billing windows (same resource)", f"{n_overlap:,}", "PASS" if n_overlap == 0 else "WARN",
    "No double counting risk" if n_overlap == 0 else "")

# --- Text problems
text_cols = [RES, SVC, UNIT, REG]
n_text = int(sum((df[c] != df[c].str.strip()).sum() for c in text_cols))
add("Extra spaces in text columns", f"{n_text:,}", "PASS" if n_text == 0 else "WARN")
units_per_service = df.groupby(SVC)[UNIT].nunique().max()
add("Max number of units per service", f"{units_per_service}", "PASS" if units_per_service == 1 else "WARN")

# --- Cost = Quantity x Rate, allowing a tolerance
calc = df[QTY] * df[RATE]
abs_diff = (calc - df[COST]).abs()
ok = np.isclose(calc, df[COST], rtol=1e-9, atol=COST_TOL_ABS)
n_bad = int((~ok).sum())
add(f"Cost = Quantity x Rate (tolerance ${COST_TOL_ABS})", f"{n_bad:,} mismatches (max difference ${abs_diff.max():.8f})",
    "PASS" if n_bad == 0 else "FAIL")

# --- Rounded cost and INR columns
tie_rows = df[(df[RCOST] - np.round(df[COST])).abs() > 0]
true_round_err = int(((df[COST] - df[RCOST]).abs() > 0.5 + 1e-6).sum())
add("Rounded Cost differs from round(Unrounded)", f"{len(tie_rows):,} rows (all are .5 ties: {sorted(tie_rows[COST].round(1).tolist())})",
    "INFO", f"Real rounding errors (difference above 0.5): {true_round_err}")
n_inr = int(((df[RCOST] * 83 - df[INR]).abs() > 0).sum())
add("Total Cost (INR) = Rounded USD x 83", f"{n_inr:,} mismatches", "INFO", "Fixed rate 83 used, not a real exchange rate")

# --- Value ranges
n_nonpos = int(((df[QTY] <= 0) | (df[RATE] <= 0) | (df[COST] <= 0)).sum())
add("Quantity, rate or cost <= 0", f"{n_nonpos:,}", "PASS" if n_nonpos == 0 else "FAIL")
util_ok = df[[CPU, MEM]].apply(lambda s: s.between(0, 100).all()).all()
add("CPU and Memory between 0 and 100", "Yes" if util_ok else "No", "PASS" if util_ok else "FAIL")
n_zero_r = int((df[RCOST] == 0).sum())
add("Rows with Rounded Cost = $0", f"{n_zero_r:,}", "WARN", "Actual cost is below $0.50; this is a rounding effect")

# --- Signs that the data is synthetic
add("CPU / Memory distribution", f"CPU mean {df[CPU].mean():.1f}%, Memory mean {df[MEM].mean():.1f}%; both spread evenly 0-100", "WARN", "Looks random-generated")
n_out_lt_in = int((df[NOUT] < df[NIN]).sum())
add("Network Outbound < Inbound", f"{n_out_lt_in:,} rows; mean Out/In ratio {(df[NOUT]/df[NIN]).mean():.3f}", "WARN", "Outbound is always slightly higher: not like real traffic")
corr = df[[COST, CPU, MEM, NIN, NOUT]].corr()[COST].drop(COST).abs().max()
add("Largest |correlation| of cost with CPU, Memory, Network", f"{corr:.3f}", "WARN", "Utilisation has no link with cost")
rate_span = df.groupby(SVC)[RATE].agg(lambda s: s.max() / s.min()).median()
add("Median max/min rate ratio within one service", f"{rate_span:,.0f}x", "WARN", "Real pricing does not vary this much inside one service")

dur_hrs = (df[END] - df[START]).dt.total_seconds() / 3600
add("Billing windows longer than 30 days (720 hrs)", f"{int((dur_hrs > 720).sum()):,} rows (max {dur_hrs.max():,.0f} hrs)", "WARN", "Daily/monthly analysis needs a method")
dec23 = int(((df[START] >= "2023-12-01") & (df[START] < "2024-01-01")).sum())
add("Rows starting in Dec 2023", f"{dec23:,}", "INFO", "Data stops on 30 Dec 2023: partial month")

dq = pd.DataFrame(checks)
print(dq.to_string())


# ======================================================================
# 3. The four anomaly flags
# ======================================================================
df["Duration (hrs)"] = dur_hrs.round(4)
g = df.groupby(SVC)[COST]
df["Service mean cost"] = g.transform("mean")
df["Service std cost"]  = g.transform("std")                      # sample std (ddof=1)
df["High-cost threshold"] = df["Service mean cost"] + Z_MULT * df["Service std cost"]
df["Cost z-score"] = (df[COST] - df["Service mean cost"]) / df["Service std cost"]

flags = pd.DataFrame({
    "ZERO_COST":    df[RCOST] == 0,
    "HIGH_COST":    df[COST] > df["High-cost threshold"],
    "LONG_WINDOW":  dur_hrs > LONG_HOURS,
    "UTIL_EXTREME": df[CPU].isin([0, 100]) | df[MEM].isin([0, 100]),
})
rule_text = {
    "ZERO_COST": "Rounded Cost = $0",
    "HIGH_COST": f"Cost above service mean + {Z_MULT} x std",
    "LONG_WINDOW": f"Window longer than {LONG_HOURS:,} hours",
    "UTIL_EXTREME": "CPU or Memory exactly 0% or 100%",
}
flag_table = pd.DataFrame({
    "Flag": flags.columns,
    "Rule": [rule_text[c] for c in flags.columns],
    "Rows": [int(flags[c].sum()) for c in flags.columns],
    "Cost of flagged rows ($)": [float(df.loc[flags[c], COST].sum()) for c in flags.columns],
})
print(flag_table.to_string())

# Details of UTIL_EXTREME
print("CPU = 0   :", int((df[CPU] == 0).sum()),   "| CPU = 100   :", int((df[CPU] == 100).sum()))
print("Memory = 0:", int((df[MEM] == 0).sum()),   "| Memory = 100:", int((df[MEM] == 100).sum()))

# Sensitivity of HIGH_COST: population std, and the z-score rounded to 2 decimals (the earlier method)
std_pop = g.transform(lambda s: s.std(ddof=0))
high_ddof0   = int((df[COST] > df["Service mean cost"] + Z_MULT * std_pop).sum())
high_z_round = int((df["Cost z-score"].round(2) > Z_MULT).sum())
print()
print("HIGH_COST, sample std (ddof=1), exact z      :", int(flags["HIGH_COST"].sum()))
print("HIGH_COST, population std (ddof=0), exact z  :", high_ddof0)
print("HIGH_COST, z rounded to 2 decimals (earlier) :", high_z_round)


# ======================================================================
# 3.1 Unique unusual-record count: is it 698?
# ======================================================================
df["No. of flags"] = flags.sum(axis=1).astype(int)
unique_unusual = int((df["No. of flags"] > 0).sum())
print("Unique unusual records (exact rule):", f"{unique_unusual:,}")

# What the earlier work did: the z-score was rounded to 2 decimals before comparing with 4
flags_prev = flags.copy()
flags_prev["HIGH_COST"] = df["Cost z-score"].round(2) > Z_MULT
unique_prev = int((flags_prev.sum(axis=1) > 0).sum())
print("Unique unusual records (earlier method, z rounded to 2 decimals):", f"{unique_prev:,}")
print("Matches the earlier figure of 698?  exact rule ->", unique_unusual == 698, "| earlier method ->", unique_prev == 698)

# The row that explains the difference
diff_rows = df[flags["HIGH_COST"] & ~flags_prev["HIGH_COST"]]
show = diff_rows[["Row No. (in CSV)", RES, SVC, COST, "High-cost threshold", "Cost z-score"]].copy()
show["Cost minus threshold ($)"] = show[COST] - show["High-cost threshold"]
print(show.to_string())


# ======================================================================
# 4. Overlapping flags: how many records have more than one flag?
# ======================================================================
n = df["No. of flags"]
dist = n.value_counts().sort_index().rename_axis("Flags on one record").reset_index(name="Records")
dist["Share of all records"] = dist["Records"] / len(df)
print(dist.to_string())

total_flags   = int(flags.values.sum())
rows_gt1      = int((n > 1).sum())                 # DIRECT count of overlapping records
extra_flags   = total_flags - unique_unusual       # flags beyond the first on each record
max_flags     = int(n.max())
print(f"Total flags                         : {total_flags:,}")
print(f"Unique flagged records              : {unique_unusual:,}")
print(f"Records with MORE THAN ONE flag     : {rows_gt1:,}   <- direct count")
print(f"Extra flags (total - unique)        : {extra_flags:,}")
print(f"Most flags on any single record     : {max_flags}")
print("Direct count equals the subtraction result only because no record has 3+ flags:", rows_gt1 == extra_flags and max_flags == 2)

# Which flags overlap with which?
multi = flags[n > 1]
combo = multi.apply(lambda r: " + ".join(multi.columns[r.values]), axis=1).value_counts().rename_axis("Flag combination").reset_index(name="Records")
print(combo.to_string())


# ======================================================================
# 5. Low-utilisation candidates
# ======================================================================
low  = (df[CPU] < LOW_UTIL)      & (df[MEM] < LOW_UTIL)
very = (df[CPU] < VERY_LOW_UTIL) & (df[MEM] < VERY_LOW_UTIL)
total_cost = float(df[COST].sum())
print("Very-low rows are a subset of low rows:", int((very & ~low).sum()) == 0)

lu_summary = pd.DataFrame([
    {"Group": f"CPU < {LOW_UTIL}% AND Memory < {LOW_UTIL}%",           "Rows": int(low.sum()),  "Share of rows": low.mean(),
     "Cost ($)": float(df.loc[low, COST].sum()),  "Share of total cost": df.loc[low, COST].sum() / total_cost,
     "Distinct resources": df.loc[low, RES].nunique()},
    {"Group": f"CPU < {VERY_LOW_UTIL}% AND Memory < {VERY_LOW_UTIL}% (very low)", "Rows": int(very.sum()), "Share of rows": very.mean(),
     "Cost ($)": float(df.loc[very, COST].sum()), "Share of total cost": df.loc[very, COST].sum() / total_cost,
     "Distinct resources": df.loc[very, RES].nunique()},
])
print(f"Total cost in the file: ${total_cost:,.2f}")
print(lu_summary.to_string())

# Is any resource idle all the time? Average utilisation per resource.
per_res = df.groupby(RES).agg(avg_cpu=(CPU, "mean"), avg_mem=(MEM, "mean"))
print(f"Lowest average CPU of any resource   : {per_res.avg_cpu.min():.1f}%")
print(f"Lowest average Memory of any resource: {per_res.avg_mem.min():.1f}%")
print(f"Resources with at least one low-util row: {df.loc[low, RES].nunique()} of {df[RES].nunique()}")
print("So these are rightsizing candidates (some billing periods), not shutdown candidates.")

# By service
unit_of = df.groupby(SVC)[UNIT].first()
svc_cost = df.groupby(SVC)[COST].sum()
by_service = (df[low].groupby(SVC)
              .agg(**{"Low-util rows": (COST, "size"), "Distinct resources": (RES, "nunique"),
                      "Low-util cost ($)": (COST, "sum"), "Avg CPU %": (CPU, "mean"), "Avg Memory %": (MEM, "mean")})
              .reset_index())
by_service.insert(1, "Usage Unit", by_service[SVC].map(unit_of))
by_service["% of service cost"] = by_service["Low-util cost ($)"] / by_service[SVC].map(svc_cost)
by_service["Hours-based service"] = by_service["Usage Unit"].eq("Hours")
by_service = by_service.sort_values("Low-util cost ($)", ascending=False).reset_index(drop=True)
print(by_service.to_string())


# ======================================================================
# 6. Savings scenarios - **ESTIMATES, NOT ACTUAL SAVINGS**
# ======================================================================
hours_services = sorted(df.loc[df[UNIT] == "Hours", SVC].unique())
print("Hours-based services found:", hours_services)
print("Same as the six expected services?", hours_services == EXPECTED_HOURS_SERVICES)

is_hours = df[UNIT].eq("Hours")
base_hours = float(df.loc[low & is_hours, COST].sum())
base_all   = float(df.loc[low, COST].sum())
print(f"\nLow-util candidate cost - 6 Hours services: ${base_hours:,.2f}  ({int((low & is_hours).sum()):,} rows)")
print(f"Low-util candidate cost - all services    : ${base_all:,.2f}  ({int(low.sum()):,} rows)")

rows = []
for name, p in SAVING_RATES.items():
    rows.append({
        "Scenario": name,
        "Assumed saving %": p,
        "ESTIMATED saving - 6 Hours services (HEADLINE) ($)": base_hours * p,
        "Headline ($ million)": round(base_hours * p / 1e6, 2),
        "Headline as % of total cost": base_hours * p / total_cost,
        "ESTIMATED saving - all services (comparison only) ($)": base_all * p,
        "All services ($ million)": round(base_all * p / 1e6, 2),
        "Label": "ESTIMATE - not actual saving",
    })
savings = pd.DataFrame(rows)
print(savings.to_string())

expected_headline = {"Low": 0.20, "Base": 0.29, "High": 0.49}
for _, r in savings.iterrows():
    exp = expected_headline[r["Scenario"]]
    print(f"{r['Scenario']:<5} headline ${r['Headline ($ million)']:.2f} million (estimate) | expected ${exp:.2f} million | match: {r['Headline ($ million)'] == exp}")


# ======================================================================
# 7. Reproduction check: earlier findings vs this notebook
# ======================================================================
def status(prev, now):
    return "MATCH" if prev == now else "DIFFERENT"

cost_low_m  = round(float(df.loc[low,  COST].sum()) / 1e6, 2)
cost_very_m = round(float(df.loc[very, COST].sum()) / 1e6, 2)
repro_rows = [
    ("Rows in file",                         124275, len(df)),
    ("Missing values",                       0,      n_missing),
    ("Full duplicate rows",                  0,      n_full_dup),
    ("Duplicate Resource+Start+End",         0,      n_key_dup),
    ("Cost = Qty x Rate mismatches",         0,      n_bad),
    ("ZERO_COST rows",                       13,     int(flags["ZERO_COST"].sum())),
    ("HIGH_COST rows",                       357,    int(flags["HIGH_COST"].sum())),
    ("LONG_WINDOW rows",                     367,    int(flags["LONG_WINDOW"].sum())),
    ("UTIL_EXTREME rows",                    28,     int(flags["UTIL_EXTREME"].sum())),
    ("Unique unusual records",               698,    unique_unusual),
    ("Records with more than one flag",      67,     rows_gt1),
    ("Low-util rows (both < 20%)",           4943,   int(low.sum())),
    ("Very-low rows (both < 10%)",           1223,   int(very.sum())),
    ("Low-util cost, $ million",             6.95,   cost_low_m),
    ("Very-low cost, $ million",             1.68,   cost_very_m),
    ("Headline saving Low, $ million",       0.20,   savings.loc[0, "Headline ($ million)"]),
    ("Headline saving Base, $ million",      0.29,   savings.loc[1, "Headline ($ million)"]),
    ("Headline saving High, $ million",      0.49,   savings.loc[2, "Headline ($ million)"]),
    ("All-services saving Low, $ million",   1.39,   savings.loc[0, "All services ($ million)"]),
    ("All-services saving Base, $ million",  2.08,   savings.loc[1, "All services ($ million)"]),
    ("All-services saving High, $ million",  3.47,   savings.loc[2, "All services ($ million)"]),
]
def fmt(v):
    return f"{v:,}" if isinstance(v, (int, np.integer)) else f"{v:,.2f}"

repro = pd.DataFrame(
    [(item, fmt(a), fmt(b), status(a, b)) for item, a, b in repro_rows],
    columns=["Item", "Earlier finding", "Reproduced now", "Status"],
)
notes = {
    "HIGH_COST rows": "Earlier method rounded the z-score to 2 decimals. Exact rule gives 358.",
    "Unique unusual records": "Follows from HIGH_COST: exact rule gives 699 (earlier 698).",
    "Records with more than one flag": "Direct count. Equals total flags - unique records only because no record has 3+ flags.",
}
repro["Note"] = repro["Item"].map(notes).fillna("")

print("Items that match :", int((repro.Status == "MATCH").sum()), "of", len(repro))
print("Items that differ:", repro.loc[repro.Status == "DIFFERENT", "Item"].tolist())
print(repro.to_string())


# ======================================================================
# 8. Save summary tables to the outputs folder
# ======================================================================
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

unusual_cost = float(df.loc[df["No. of flags"] > 0, COST].sum())
overlap_summary = pd.DataFrame([
    {"Measure": "Total flags (sum of the 4 flags)",                    "Value": total_flags},
    {"Measure": "Unique unusual records",                              "Value": unique_unusual},
    {"Measure": "Records with exactly 1 flag",                         "Value": int((n == 1).sum())},
    {"Measure": "Records with more than 1 flag (direct count)",        "Value": rows_gt1},
    {"Measure": "Records with 3 or more flags",                        "Value": int((n >= 3).sum())},
    {"Measure": "Extra flags (total flags - unique records)",          "Value": extra_flags},
    {"Measure": "Cost of all unique unusual records ($)",              "Value": round(unusual_cost, 2)},
])
tables = {
    "01_data_quality_checks":          dq,
    "02_anomaly_flag_counts":          flag_table,
    "03_flag_overlap_summary":         overlap_summary,
    "04_flag_combinations":            combo,
    "05_flags_per_record":             dist,
    "06_low_utilisation_summary":      lu_summary,
    "07_low_utilisation_by_service":   by_service,
    "08_savings_scenarios_ESTIMATES":  savings,
    "09_reproduction_check":           repro,
}
for name, t in tables.items():
    t.to_csv(os.path.join(TABLE_DIR, name + ".csv"), index=False)

xlsx_path = os.path.join(OUT_DIR, "04_summary_tables.xlsx")
with pd.ExcelWriter(xlsx_path, engine="openpyxl") as xw:
    for name, t in tables.items():
        t.to_excel(xw, sheet_name=name[:31], index=False)

print("Saved", len(tables), "CSV tables in:", TABLE_DIR)
print("Saved Excel workbook :", xlsx_path)
for f in sorted(os.listdir(TABLE_DIR)): print("  -", f)


# ======================================================================
# 9. Conclusions
# ======================================================================
print("DATA QUALITY")
print(f"  Missing values {n_missing}, full duplicates {n_full_dup}, key duplicates {n_key_dup}, Cost = Qty x Rate mismatches {n_bad}.")
print("  The data is clean but looks synthetic (random utilisation, no link between cost and utilisation).")
print()
print("ANOMALY FLAGS (exact rule: cost above service mean + 4 std, z-score not rounded)")
for _, r in flag_table.iterrows(): print(f"  {r['Flag']:<13} {r['Rows']:>4}")
print(f"  Total flags {total_flags}, unique unusual records {unique_unusual}  (earlier report said 698 because the z-score was rounded)")
print(f"  Records with more than one flag: {rows_gt1} (direct count); the most flags on one record is {max_flags}.")
print()
print("LOW UTILISATION")
print(f"  Both < {LOW_UTIL}%: {int(low.sum()):,} rows, ${df.loc[low, COST].sum():,.0f}.   Both < {VERY_LOW_UTIL}%: {int(very.sum()):,} rows, ${df.loc[very, COST].sum():,.0f}.")
print()
print("SAVINGS - ESTIMATES ONLY, NOT ACTUAL SAVINGS (assumed 20% / 30% / 50% rightsizing)")
for _, r in savings.iterrows():
    print(f"  {r['Scenario']:<5} 6 Hours services (headline): ${r['Headline ($ million)']:.2f} million   |   all services: ${r['All services ($ million)']:.2f} million")
