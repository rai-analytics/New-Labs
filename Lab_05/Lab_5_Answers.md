# Lab 5: Questions & Reflections

**Task 1 Question:**
- **What are three fields that contribute to data science?**
  Computer Science (Programming), Statistics/Mathematics, and Domain Expertise (Business Knowledge).

**Task 2 Question:**
- **Which type would be best for recording birth dates of customers?**
  The `datetime` (or Date) variable type, because it allows you to perform chronological calculations like finding the customer's exact age.

**Task 3 Question:**
- **How are lists and tuples different? Why is a table more useful in analytics?**
  Lists are mutable (they can be changed), whereas tuples are immutable (they cannot be changed after creation). A table (DataFrame) is more useful in analytics because it aligns data into structured rows and columns, allowing you to easily perform aggregations, filtering, and mathematical operations across entire datasets.

**Task 4 Question:**
- **What is the difference between a column and a row in this dataset?**
  A row represents a single record or entity (e.g., all the data belonging to one specific student like Ali). A column represents a specific attribute or feature measured across all entities (e.g., the 'Age' of every student in the dataset).

**Task 5 Question:**
- **Which columns are qualitative? Which are quantitative?**
  In the `df_students` dataset, `Name`, `City`, and `Gender` are qualitative (categorical). `Age` is quantitative (numerical).

**Task 6 Question:**
- **Why is text data considered unstructured?**
  Text data lacks a predefined schema or relational structure. It cannot be placed into a traditional database table and mathematically analyzed without first undergoing complex processing (like Natural Language Processing) to extract meaningful, structured features.

**Task 7 Question:**
- **What kind of information does metadata provide about a dataset?**
  Metadata provides "data about the data." It shows the structural dimensions (shape: number of rows and columns) and the schema (the specific data types of each column, such as `int64` or `object`), which is essential to know before applying cleaning or analytical algorithms.

**Task 8: Big Data Research**
- **The 5 Vs of Big Data:**
  1. Volume (massive scale of data)
  2. Velocity (high speed of incoming data)
  3. Variety (different formats: structured, unstructured, semi-structured)
  4. Veracity (uncertainty or trustworthiness of the data)
  5. Value (the business insight that can be extracted)
- **Why can’t traditional tools handle big data efficiently?**
  Traditional tools like Excel crash when row limits (like 1.04 million rows) are exceeded. Relational databases also struggle to ingest unstructured data (like live video or millions of tweets per second) fast enough to be useful.

**Task 10: Reflection and Report**
- **What was the most challenging part of this lab? How does understanding data types and structures help in analytics?**
  The most challenging part of this lab was shifting from thinking about data as just text on a screen to thinking about it as specific, restricted structural objects (like dates vs strings vs booleans). Understanding data types and structures is the absolute foundation of analytics. If you try to calculate an average on an 'object' (string) column instead of an integer column, the entire analytical pipeline breaks. Proper categorization ensures that algorithms process the data correctly and produce accurate business insights.
