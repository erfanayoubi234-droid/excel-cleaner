# Excel Merger and Cleaner

Merges many Excel files into one clean file, and reports the problems it finds.

## What it does
- Combines all .xlsx files in a folder
- Removes blank rows and duplicate rows
- Fixes extra spaces and capital letters
- Finds values that should be numbers but contain text
- Saves a problem report with the file name, row number and column

## How to use
1. Put the Excel files in the input folder
2. Edit the settings at the top of merger.py
3. Run: python merger.py
4. Find the result in the output folder

## Example
(add your before and after screenshots here)

## Requirements
Python 3, pandas, openpyxl