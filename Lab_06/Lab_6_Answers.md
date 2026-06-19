# Lab 6: Data Analytics ETL (Tasks 8-15)

*Note: Tasks 8-15 are pure coding tasks simulating real-world Extract, Transform, Load (ETL) pipelines. There are no explicit theoretical questions to answer for this section, as the deliverable is the code and its output. However, here is a quick summary of what the code achieves, which you can use if the instructor asks you to explain your workflow.*

**Task 8 Summary (E-Commerce):**
We removed duplicate rows to ensure data integrity and converted `Cost of the Product` and `Customer rating` into numerical formats (`float` and `int`) so they can be used in mathematical calculations.

**Task 9 Summary (Amazon Reviews):**
We engineered a new feature (`review_length`) by splitting the text into words and counting them. This allowed us to filter out superficial reviews and focus only on detailed feedback (length > 50 words).

**Task 10 Summary (Air Quality):**
We converted a standard string date into a `datetime` index, which allowed us to resample (aggregate) daily pollution readings into a clean monthly average (`ME`) for easier trend visualization.

**Task 11 Summary (Yelp JSON):**
JSON data often has nested dictionaries (e.g., attributes inside attributes). We used `pd.json_normalize()` to flatten these nested structures into standard columns so they could be merged back into a flat DataFrame.

**Task 12 Summary (Student Performance):**
We prepared data for machine learning by binning continuous math scores into categorical grades (A-F), applying One-Hot Encoding to categorical demographics, and manually normalizing the math scores to a scale of 0 to 1 to prevent large numbers from skewing a model.

**Task 13 Summary (Google Play):**
We wrapped our cleaning logic (Regex removing `+` and `$` symbols) into a reusable Python function `etl_pipeline()`. This simulates a production environment where data cleaning is automated rather than done row-by-row.

**Task 14 Summary (Global Terrorism):**
We performed EDA by aggregating counts (using `value_counts()` and `groupby().size()`) to find the top affected countries and track the frequency of attacks over time.

**Task 15 Summary (US Accidents):**
We replicated Excel's Power Query functionality entirely in Python by appending (concatenating) two years of data, merging (joining) a reference table for state names, and reshaping the data using a `pivot_table` to summarize accident severity by state.
