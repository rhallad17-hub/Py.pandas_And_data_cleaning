# Py.pandas_And_data_cleaning
### Business Problem
The original customer sales dataset contained data-quality issues that could affect analysis, including duplicate records, missing customer IDs, inconsistent gender and location formats, dates stored as text, and invalid age values. It also included negative and unusually high purchase amounts that needed investigation before being used in analysis.

### Project Goal
I cleaned and standardized the dataset to make it more consistent and reliable for future analysis. Rather than changing every unusual value automatically, I checked questionable purchase amounts so that possible refunds or high-value transactions would not be removed without review.

### What I Did
- Inspected the dataset’s structure, row and column count, missing values, duplicates, and summary statistics.
- Removed duplicate rows and records with missing `Customer_ID`.
- Converted the `Age` column to numeric, treated ages below 18 or above 100 as invalid, and replaced missing or invalid ages with the median.
- Standardized gender values, such as `M`, `F`, `male`, and `FEMALE`, into consistent categories.
- Standardized city and country names by removing extra spaces and applying consistent capitalization.
- Converted signup and last-purchase dates from text to datetime format.
- Identified negative and unusually high purchase amounts for review instead of deleting them automatically.
- Ran final data-quality checks on the cleaned dataset, including its dimensions, duplicates, data types, and summary statistics.

### Tools and Skills
**Python, Pandas, data profiling, data cleaning, missing-value handling, duplicate removal, data standardization, date conversion, outlier investigation, and data export.**

### Outcome
I created a cleaner, more consistent customer sales dataset and exported it in both CSV and Excel formats. The cleaned files are ready to be used for further analysis and visualization.
