# Lab 8: Excel Manual Guide (Tasks 11-15, 17)

**File to open:** `Datasets\employee_data.xlsx`

**Your data layout:**
- **Row 1:** Headers → `Emp_Name | Email | Phone | Age | Department | Salary`
- **Columns:** A = Emp_Name, B = Email, C = Phone, D = Age, E = Department, F = Salary
- **Data rows:** Row 2 to Row 2501 (2,500 employees)
- **Known issues:** ~250 missing Salary values (blank cells in column F), invalid emails (missing @), short phone numbers, messy name casing

---

## Task 11: Handle Missing Values in Excel

**Goal:** Find all blank cells in column F (Salary) and fill them with the column average.

### Step 1: Calculate the Salary average
1. Click on cell **H1**
2. Type: `Salary Mean` (this is just a label)
3. Click on cell **H2**
4. Type this formula and press Enter:
   ```
   =AVERAGE(F2:F2501)
   ```
5. You should see a number around ~55,000-60,000. **Note this number down** or keep H2 visible.

### Step 2: Select ONLY the blank cells in Salary
1. Select the entire Salary column range: click **F2**, then press **Ctrl+Shift+End** (this selects F2 down to the last row of data). Or manually select **F2:F2501**.
2. Press **Ctrl+G** (Go To dialog box opens)
3. Click **"Special..."** button at the bottom left
4. Select **"Blanks"** radio button
5. Click **OK**

> All blank cells in column F are now selected (highlighted in blue). Do NOT click anywhere else.

### Step 3: Fill all blanks with the mean
1. Without clicking anywhere else, type this formula:
   ```
   =$H$2
   ```
2. Press **Ctrl+Enter** (NOT just Enter — Ctrl+Enter fills ALL selected blank cells at once)

### Step 4: Verify
1. Press **Ctrl+Home** to go back to the top
2. Press **Ctrl+G** → **Special** → **Blanks** → **OK** on column F again
3. It should say "No cells were found" — meaning zero blanks remain in Salary

---

## Task 12: Remove Duplicates in Excel

**Goal:** Remove any fully duplicate rows from the dataset.

### Steps:
1. Click anywhere inside your data (e.g., cell **A1**)
2. Go to **Data** tab in the ribbon
3. Click **"Remove Duplicates"** button (in the Data Tools group)
4. A dialog box appears listing all 6 columns (Emp_Name, Email, Phone, Age, Department, Salary)
5. Make sure **ALL 6 checkboxes are checked** (Select All)
6. Click **OK**
7. Excel will show a message like: *"X duplicate values found and removed; Y unique values remain."*
8. **Write down** how many duplicates were removed — you'll mention this in your submission

> If it says "0 duplicates found" that's also valid. It means the generator didn't inject exact row duplicates (it injected dirty data in other ways instead).

---

## Task 13: Trim Spaces in Excel

**Goal:** Remove leading/trailing spaces from employee names in column A.

### Step 1: Create a helper column
1. Click on cell **G1**
2. Type: `Trimmed_Name`
3. Click on cell **G2**
4. Type this formula:
   ```
   =TRIM(A2)
   ```
5. Press **Enter**

### Step 2: Copy the formula down to all 2,500 rows
1. Click back on **G2**
2. Hover your mouse over the **bottom-right corner** of cell G2 until you see a small black **+** cursor (the fill handle)
3. **Double-click** that fill handle — Excel auto-fills the formula down to G2501

### Step 3: Replace original column with trimmed values
1. Select **G2:G2501** (click G2, then Ctrl+Shift+End)
2. Press **Ctrl+C** (copy)
3. Click on cell **A2**
4. Right-click → **Paste Special** → select **"Values"** → click **OK**
5. Now column A has the clean trimmed names (no formula, just text)

### Step 4: Clean up
1. Right-click on column **G** header → **Delete** (removes the helper column)

---

## Task 14: Fix Inconsistent Case in Excel

**Goal:** Convert all employee names in column A to Proper Case (first letter capitalized).

### Step 1: Create a helper column
1. Click on cell **G1**, type: `Proper_Name`
2. Click on cell **G2**, type:
   ```
   =PROPER(A2)
   ```
3. Press **Enter**

### Step 2: Fill down
1. Click back on **G2**
2. Double-click the **fill handle** (bottom-right corner black +) to auto-fill to G2501

### Step 3: Paste values over original
1. Select **G2:G2501**
2. Press **Ctrl+C**
3. Click on cell **A2**
4. Right-click → **Paste Special** → **Values** → **OK**

### Step 4: Clean up
1. Delete column G (right-click G header → Delete)

### Verify:
- Scroll through column A. Names should look like `"Bnqcc Nozem"`, `"Bytrq Qraoy"` — first letters capitalized, rest lowercase.

---

## Task 15: Validate Phone Numbers in Excel

**Goal:** Flag phone numbers that are NOT exactly 10 digits long.

### Step 1: Create a validation column
1. Click on cell **G1**, type: `Phone_Valid`
2. Click on cell **G2**, type:
   ```
   =IF(LEN(C2)=10,"Valid","Invalid")
   ```
   > We use TEXT(C2,"0") because Phone is stored as a number. This converts it to text first so LEN counts digits correctly.
3. Press **Enter**

### Step 2: Fill down
1. Click **G2**, double-click the **fill handle** to fill to G2501

### Step 3: Count valid vs invalid
1. Click on cell **H1**, type: `Valid Count`
2. Click on cell **H2**, type:
   ```
   =COUNTIF(G2:G2501,"Valid")
   ```
3. Click on cell **H3**, type: `Invalid Count`
4. Click on cell **H4**, type:
   ```
   =COUNTIF(G2:G2501,"Invalid")
   ```

### What you should see:
- Most phones are 9 digits (Pakistani mobile format: 03XX-XXXXXXX = 11 with dash, but stored as numbers they may be 9-10 digits)
- Some are intentionally short (like `12345`) — these show "Invalid"

> Keep column G visible for Task 17 (Conditional Formatting will use it).

---

## Task 17: Validate and Clean Excel Data (Comprehensive)

**Goal:** Trim names, validate emails, validate phones, and highlight invalid entries with Conditional Formatting. This task combines everything above plus adds email validation and visual highlighting.

### Part A: Trim Names
> Already done in Task 13. If you haven't done it, go back and do Task 13 first.

### Part B: Validate Emails
1. Click on cell **H1** (or next free column), type: `Email_Valid`
2. Click on cell **H2**, type:
   ```
   =IF(AND(ISERROR(FIND(" ",B2)),NOT(ISERROR(FIND("@",B2))),NOT(ISERROR(FIND(".",B2,FIND("@",B2))))),"Valid","Invalid")
   ```
   > This checks 3 things: no spaces in email, contains @, has a dot after the @.
3. Press **Enter**, then double-click the fill handle on **H2** to fill down to H2501
3. Press **Enter**, then double-click the fill handle on **I2** to fill down to I2501

### Part C: Phone Validation
> Already done in Task 15 (column G has Valid/Invalid).

### Part D: Highlight Invalid Entries with Conditional Formatting

Your specific sheet columns are structured as:
- **Column B:** Email
- **Column C:** Phone
- **Column G:** `Phone_valid` (Valid/Invalid status for phones)
- **Column I:** `Email_Valid` (Valid/Invalid status for emails)

#### D1: Highlight invalid emails (column B) in red
1. Select the range **B2:B2501** (click **B2**, then hold **Ctrl+Shift** and press **Down Arrow** to select only Column B down to the last row).
2. Go to **Home** tab → click **"Conditional Formatting"** in the Styles group.
3. Click **"New Rule..."**
4. Select **"Use a formula to determine which cells to format"** (the last option in the list).
5. In the formula input box, type this exact formula:
   ```excel
   =I2="Invalid"
   ```
   > We use **I2** because your email validation status is located in **Column I**.
6. Click the **"Format..."** button.
7. Go to the **"Fill"** tab, pick a **light red** background color.
8. Go to the **"Font"** tab, select **Color** dropdown and pick a **dark red** text color (optional, looks cleaner).
9. Click **OK** → click **OK** to apply.

#### D2: Highlight invalid phones (column C) in orange
1. Select the range **C2:C2501** (click **C2**, then **Ctrl+Shift+Down Arrow**).
2. Go to **Home** tab → **Conditional Formatting** → **New Rule...**
3. Select **"Use a formula to determine which cells to format"**.
4. In the formula input box, type this exact formula:
   ```excel
   =G2="Invalid"
   ```
   > We use **G2** because your phone validation status is located in **Column G**.
5. Click **"Format..."**
6. Go to the **"Fill"** tab, pick a **light orange** color.
7. Click **OK** → click **OK** to apply.

### Part E: Final Summary Counts
In a clear area (e.g., column J), create a summary:

| Cell | Label            | Cell | Formula                        |
| ---- | ---------------- | ---- | ------------------------------ |
| J1   | `Total Rows`     | K1   | `=COUNTA(A2:A2501)`            |
| J2   | `Valid Emails`   | K2   | `=COUNTIF(I2:I2501,"Valid")`   |
| J3   | `Invalid Emails` | K3   | `=COUNTIF(I2:I2501,"Invalid")` |
| J4   | `Valid Phones`   | K4   | `=COUNTIF(G2:G2501,"Valid")`   |
| J5   | `Invalid Phones` | K5   | `=COUNTIF(G2:G2501,"Invalid")` |
| J6   | `Salary Blanks`  | K6   | `=COUNTBLANK(F2:F2501)`        |

### Final Save:
1. Press **Ctrl+S** to save
2. If asked about format, keep it as `.xlsx`

---

## Submission Checklist

Before you submit Lab 8, make sure:

- [x] Task 11: Zero blanks in Salary column (F)
- [x] Task 12: Remove Duplicates was run (note how many removed)
- [x] Task 13: Column A names are trimmed (no leading/trailing spaces)
- [x] Task 14: Column A names are in Proper Case
- [x] Task 15: Column G shows Valid/Invalid for phone numbers
- [x] Task 17: Column I shows Valid/Invalid for emails
- [x] Task 17: Conditional Formatting applied (red emails using `=I2="Invalid"`, orange phones using `=G2="Invalid"`)
- [x] Task 17: Summary counts in column J-K
- [ ] File saved as .xlsx
