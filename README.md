NAME: IBIZUGBE MICHAEL GREGORY
MATRIC NO: 24/14703
DEPARTMENT: CYBER SECURITY


# Simple Expense Tracker (CLI) - SEN 201 Assignment

## Project Overview
This is a Command Line Interface (CLI) application developed for the SEN 201 course. The project tracks daily expenses and demonstrates a clear alignment between Software Development Life Cycle (SDLC) planning and technical implementation.

---

## SDLC Methodology

### 1. Requirement Analysis
The goal was to create a lightweight tool to manage personal finances. 
- **Functional Requirements:** Users must be able to input an item name and its cost, view the list of items, and see a calculated total.
- **Non-Functional Requirements:** The code must be readable, modular, and use consistent naming conventions.

### 2. Design Phase
During this phase, the data structure and function names were defined to ensure consistency.
- **Data Structure:** A list of dictionaries `expenses = []`.
- **Planned Nomenclature (Functions):**
    - `add_expense(item_name, amount)`
    - `show_expenses()`
    - `get_total()`

### 3. Implementation
The project was implemented in Python 3. The code follows the exact nomenclature defined in the Design Phase to ensure architectural integrity.

### 4. Testing
The system was tested using the following test cases:
1. **Input:** "Notebook", 5 -> **Expected:** Item added successfully.
2. **Input:** "Coffee", 3 -> **Expected:** Item added successfully.
3. **Action:** View Total -> **Expected:** Output should be exactly 8.

### 5. Deployment & Maintenance
The code is deployed via GitHub. Future maintenance would involve adding a feature to save the data to a `.txt` or `.csv` file.

---

## How to Run the Implementation
1. Ensure you have Python installed.
2. Clone this repository:
   ```bash
   git clone [https://github.com/michaelgregoryibizugbe/Sen201-SLDC--SIMPLE_EXPENSE_TRACKER_CLI-.git](https://github.com/michaelgregoryibizugbe/Sen201-SLDC--SIMPLE_EXPENSE_TRACKER_CLI-.git)
