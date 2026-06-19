# Lab 4: Questions & Reflections

**Task 1 Question:**
- **Which variable is qualitative and which is quantitative?**
  `students` is qualitative (categorical data representing names). `marks` is quantitative (numerical data representing scores).

**Task 2 Question:**
- **Is this structured or unstructured data?**
  It is structured data. The Iris dataset is organized in a tabular format with predefined rows and columns.

**Task 3 Question:**
- **Which columns are quantitative? Which are qualitative?**
  Quantitative columns: `sepal_length`, `sepal_width`, `petal_length`, `petal_width` (they are numeric floats).
  Qualitative column: `species` (it is a categorical text string).

**Task 4 Question:**
- **Why is text considered unstructured?**
  Text is unstructured because it does not follow a predefined data model or schema. It cannot be easily placed into a traditional relational database (like an Excel sheet with strict numeric rules) without first being processed or analyzed (e.g., using natural language processing to extract sentiment).

**Task 5 Question:**
- **Identify each column’s category (qualitative, quantitative, or unstructured).**
  - `Customer`: Qualitative (Nominal)
  - `Rating`: Quantitative (Discrete/Ordinal)
  - `Review`: Unstructured (Text)

**Task 6 Question:**
- **Why is metadata important for data management?**
  Metadata is "data about data." It tells you the shape, size, and data types of your dataset before you run any heavy algorithms. It is essential for knowing how to clean the data and ensuring that the correct analytical methods are applied (e.g., you cannot run a statistical mean on an "object" data type).

**Task 7 Question:**
- **How is JSON different from a CSV file?**
  A CSV is purely flat and tabular (rows and columns). JSON is semi-structured; it uses key-value pairs and allows for nested data (like lists inside dictionaries), making it much more flexible for web APIs and hierarchical data.

**Task 8 Question:**
- **Which files are unstructured? Why?**
  Files like `.png`, `.jpg`, `.mp3`, or raw `.txt` files are unstructured. They contain data (images, sound, raw text) but do not have a strict tabular structure that a database can query directly without specialized processing.

**Task 9: Understand Big Data Concepts**
- **What are the 5 Vs of Big Data?**
  1. Volume (massive amounts of data)
  2. Velocity (speed of data generation)
  3. Variety (structured, unstructured, and semi-structured types)
  4. Veracity (accuracy and trustworthiness of the data)
  5. Value (usefulness for decision-making)
- **Write 3 examples of real-world big data sources.**
  1. Social media feeds (e.g., millions of daily posts/videos on Twitter or Instagram).
  2. IoT sensor networks (e.g., smart meters reporting temperature data every second).
  3. E-commerce transaction logs (e.g., Amazon tracking every click and purchase globally).

**Task 10 (Mini Project) Reflection / Summary:**
For the mini-project, I created an Employee Dataset containing mixed data types. The `Emp_ID` and `Salary_PKR` columns represent structured, quantitative data. The `Department` column represents structured, qualitative data. Finally, the `Performance_Review` column represents unstructured text data. Extracting the metadata (shape and dtypes) allowed me to clearly see which columns were ready for numerical analysis (int64) and which required text processing (object), demonstrating the importance of data categorization before starting any analytics pipeline.
