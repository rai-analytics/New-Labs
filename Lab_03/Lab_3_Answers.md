# Lab 3: Questions & Reflections

**Task 1 Questions:**
- **What happens if you add another score to the list?**
  The list becomes longer, and the average score calculation will change because both the `sum()` and `len()` values will update to reflect the new element. You can add an element using `scores.append(new_value)`.
- **How can you remove a value from the list?**
  You can use `scores.remove(value)` to remove a specific item by its name, or `scores.pop(index)` to remove an item based on its position in the list.

**Task 2 Reflection:**
- **Can you change a tuple element? Why or why not?**
  No, you cannot change a tuple element. Tuples in Python are "immutable." This is by design to protect data from being accidentally changed. It makes tuples faster and more memory-efficient than lists for storing constant data like days of the week or subject names.

**Task 3 Questions:**
- **What are rows and columns in this DataFrame?**
  The rows represent individual records (each row is a specific student's data). The columns represent the variables or attributes (like Math scores and Science scores).
- **How can you access the Science column?**
  `df['Science']`

**Task 4 Reflection:**
- **What does axis=1 represent?**
  It tells pandas to look at the columns. `axis=0` refers to rows, so `axis=1` means we are explicitly telling the `.drop()` function to drop a column, not a row.
- **How would you rename a column?**
  Using the `.rename()` function. For example: `df.rename(columns={'Science': 'Science_Score'}, inplace=True)`
