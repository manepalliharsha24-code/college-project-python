# 09. Student Marks Matrix Analysis

**Python Activity-Based Learning (ABL) Assignment**

## 1. Problem statement
Analyse a matrix of student marks across subjects, calculate student totals and subject averages, identify top performers, and detect subjects with low average performance.

## 2. Objectives
1. Store student marks in a nested list.
2. Calculate totals and averages for students and subjects.
3. Identify the top student and low-average subjects.

## 3. Assumptions
- Rows represent students and columns represent subjects.
- All students have marks for the same subjects.
- Marks are between 0 and 100.
- A subject average below 50 is considered low.

## 4. Algorithm
1. Start the program.
2. Initialize the sample input data and required variables.
3. Process each record using the conditions and calculations stated above.
4. Store or update the required results.
5. Display individual results and the final summary.
6. Stop.

## 5. Flowchart
The flowchart is provided in [`flowchart.mmd`](flowchart.mmd). It can be viewed in a Mermaid-compatible Markdown preview.

## 6. Pseudocode
```text
START
    Prepare the sample input records
    Initialize required totals and counters
    FOR each record:
        Read the values
        Check the stated conditions
        Perform the required calculation
        Update lists, totals, or counters
        Display the record result
    END FOR
    Display the final summary
STOP
```

## 7. Python source code
The complete program is available in [`solution.py`](solution.py).

**Concepts used:** Nested lists, loops, row-wise and column-wise calculations.

## 8. Test cases
| Test | Input / condition | Expected result |
|---|---|---|
| 1 | Run the supplied sample data | Program completes and prints a report |
| 2 | Use a valid normal record | Correct calculation / processing is displayed |
| 3 | Use a boundary value from the stated rules | Correct threshold or slab rule is applied |
| 4 | Use an invalid, insufficient, or failing record where applicable | Program reports rejection, warning, or ineligibility without crashing |


The supplied sample execution is saved in [`sample_output.txt`](sample_output.txt). Run `python solution.py` to reproduce it.

## 9. Output screenshot
See [`output_screenshot.png`](output_screenshot.png), generated from the program's sample console output.

## 10. Conclusion
The program demonstrates how Python can be used to solve the stated case study using the concepts listed in the prescribed ABL syllabus. The sample data can be changed to test additional situations.
