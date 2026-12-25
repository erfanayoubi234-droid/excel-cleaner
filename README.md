# Excel Merger and Cleaner

A Python tool that combines many Excel files into one clean file and produces reports on the problems it finds.

## What it does
- Combines all .xlsx files in a folder into one file
- Removes blank rows
- Fixes extra spaces and capital letters, then removes exact duplicate rows
- Finds values that should be numbers but contain text (for example "ninety"),
  and reports the file, row and column
- Flags rows that might be the same person (same name and class, different details)
  for you to review. It does not delete them.
- Prints a summary of how many blank rows and duplicates were removed

## Output files
- `clean_result.xlsx`: the cleaned data. A value that is text instead of a number
  becomes an empty cell, and the original text is saved in `problems.xlsx`.
- `problems.xlsx`: values that are not numbers, with file, row and column
- `possible_duplicates.xlsx`: rows to review by hand
- `summary.xlsx`: counts of files read, rows removed and problems found

## Example
Messy input file:

![before](screenshots/before.png)

Clean result:

![after](screenshots/after.png)

What the tool reports:

![report](screenshots/report.png)

## How to use
1. Install the requirements: `pip install pandas openpyxl`
2. Put your Excel files in the `sample_input` folder
3. Edit the settings at the top of `merger.py` (column names, header row)
4. Run: `python merger.py`
5. Find the results in the `sample_output` folder

## About the sample data
All names and scores in `sample_input` are randomly generated with
`make_sample_data.py`. They are not real people.

## Requirements
Python 3, pandas, openpyxl