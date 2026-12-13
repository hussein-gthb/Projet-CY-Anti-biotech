README.md
# CY-Antibio-Tech Project

préING2 (2026–2027) — CY Tech  
Authors Gael Tegon, Houssein ISMAIL
---

## Project Overview

Reads a CSV file with live bacteria counts, then creates 3 graphs and
3 filtered CSV files.
---

## Project Structure

- "main.py" (main Python script that generates the graphs and output files).
- "README.md" (documentation file explaining how to use the project).
- "input/" (folder containing the raw input CSV files).
- "output/" (folder where the 3 processed files are saved).
- "images/" (folder where the 3 generated PNG graphs are saved).
---

## How to Run and Use

- Requirements: Python 3 and "matplotlib" must be installed.
- Place the input CSV file inside the "input/" folder, and make sure the "output/" and "images/" folders exist so the processed CSV files and graphs can be saved.
- Open a terminal at the root of the project and run "python main.py".
- Once the program starts, type the exact name of the CSV file located in "input/" and press Enter.
---

## Functional Limitations

- If the user enters a filename that does not exist in "input/" or makes a typo, the program crashes with a "FileNotFoundError" instead of asking again.
- The script relies on fixed column indices ("mouse_ID" at 1, "treatment" at 2, "experimental_day" at 5, "sample_site" at 8, and "counts" at 9) separated by ";". Any change in column order or delimiter will cause errors.
- If the "images/" and "output/" folders are not created before launching the program, the program crashes.
- Cecal and ileal box plots strictly filter measurements where "experimental_day == 0" (21st day of life), data from other days are ignored.
- Because every count is transformed with "log10(count)", a value equal to or less than "0" (or a missing value) raises a "ValueError".
- Existing files in "output/" and "images/" are overwritten every time the script is run.

