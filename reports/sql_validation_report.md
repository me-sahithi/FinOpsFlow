\# FinOpsFlow – SQL and SQLite Validation Report



\## 1. Project Information



\*\*Project:\*\* FinOpsFlow – Cloud Cost Intelligence \& Unit Economics Engine  

\*\*Module:\*\* SQL and SQLite Implementation  

\*\*Database:\*\* SQLite  

\*\*Source Dataset:\*\* `data/master\_v0.1.csv`



\## 2. Database Setup



\- Installed SQLite 3.55.0 (64-bit).

\- Configured SQLite in Windows PATH.

\- Created the database `data/finopsflow.db`.

\- Successfully executed the database schema script.



\## 3. Database Tables Created



Five tables were created:



1\. `staging\_cloud\_billing`

2\. `dim\_service`

3\. `dim\_resource`

4\. `dim\_month`

5\. `fact\_cloud\_billing`



The database follows a star-schema structure, with the billing fact table connected to service, resource and month dimensions.



\## 4. Data Import



Imported the cleaned master dataset into the staging table.



| Validation | Result |

|---|---:|

| Imported records | 124,275 |

| Unique services | 23 |

| Unique resources | 1,000 |

| Unique months | 24 |



\## 5. Dimension and Fact Table Population



Successfully populated all dimension and fact tables.



| Table | Records |

|---|---:|

| dim\_service | 23 |

| dim\_resource | 1,000 |

| dim\_month | 24 |

| fact\_cloud\_billing | 124,275 |



\## 6. Data Integrity Validation



\### Foreign Key Validation



Executed `PRAGMA foreign\_key\_check`.



\*\*Result:\*\* No foreign key violations were returned.



\### Cost Reconciliation



Compared total unrounded cost between the staging and fact tables.



| Source | Total Cost ($) |

|---|---:|

| Staging table | 176,460,601.38 |

| Fact table | 176,460,601.38 |

| Difference | 0.00 |



\*\*Result:\*\* Cost reconciliation passed.



\## 7. SQL Analysis Queries



Created and executed 10 SQL analysis queries covering:



1\. Total cloud cost.

2\. Cost by cloud service.

3\. Cost by region.

4\. Monthly cloud cost.

5\. Top 10 expensive resources.

6\. Low CPU utilisation records.

7\. Average CPU and memory utilisation.

8\. Cost by service and region.

9\. Total billing record count.

10\. Monthly billing record count.



\*\*Execution result:\*\* All 10 queries executed without errors.



\## 8. Files Created



\- `sql/01\_create\_schema.sql`

\- `sql/02\_populate\_tables.sql`

\- `sql/03\_analysis\_queries.sql`

\- `reports/sql\_validation\_report.md`

\- `data/finopsflow.db`



\## 9. Conclusion



The SQLite database was successfully created and populated using the cleaned FinOpsFlow master dataset.



All expected record counts matched. Foreign key validation returned no violations, and total unrounded cost reconciled exactly between the staging and fact tables.



The SQL analysis queries were executed successfully.



The SQL and SQLite implementation is ready for further integration with the FinOpsFlow project, subject to final team review and documentation checks.

