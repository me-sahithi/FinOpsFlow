Date Cleaning Report for FinOpsFlow

1. Purpose

To analyze and prepare the usage date columns for further analysis.

2. Details of the dataset

Total Records: 124,275 Records

Initial columns: 15

Date range: January 1, 2022 - December 31, 2023

3. Completed Tasks

Imported original data set using Python and Pandas.

Converted Usage Start Date and Usage End Date to datetime format.

Verified for missing and invalid date.

Estimated usage time in hours.

Check for durations of zero and negative.

Records identified during multiple calendar months.

Created a usage_month column from the usage start date.

Saved the cleaned data set separately.


4. Results of Validation

Check Result 

Number of records

124,275 

Start dates missing

0 

End dates missing

0 

Negative time spans

0 

Duration zero 0

Records covering several months

22,592 

Months including

24 

5. Created extra columns

duration_hours: Usage duration in hours.

spans_months: Finds records that span multiple calendar months.

usage_month: Month calculated from the usage starting date.

6. Hypothesis

Usage records that span multiple months are assigned to the month in which usage commenced. They didn’t pro-rate their costs over months. This convention should be considered when performing a monthly cost analysis.

7. Outputs

Notebook: notebooks/date_cleaning.ipynb 

Cleaned data set: date_cleaned_data.csv

8. Closing remarks

Date conversion, duration calculation and date validation was successful. Assuming the above monthly allocation, the cleaned dataset is ready for further analysis in the team.