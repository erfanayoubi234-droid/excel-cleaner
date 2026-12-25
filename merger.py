import glob
import os
import pandas as pd

# ---------- Settings ----------
INPUT_FOLDER = "sample_input"
OUTPUT_FOLDER = "sample_output"
OUTPUT_FILE = "clean_result.xlsx"
HAS_HEADER = True
COLUMN_NAMES = ["Name", "Class", "Score"]   # used only when HAS_HEADER is False

TEXT_COLUMNS = ["Name", "Class"]            # columns that contain text
TITLE_COLUMNS = ["Name"]                    # text to turn into Title Case
LOWER_COLUMNS = ["Class"]                   # text to turn into lowercase
NUMBER_COLUMNS = ["Score"]                  # columns that must contain numbers
KEY_COLUMNS = ["Name", "Class"]             # rows sharing these may be the same person
# ------------------------------

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

problems_path = os.path.join(OUTPUT_FOLDER, "problems.xlsx")
possible_path = os.path.join(OUTPUT_FOLDER, "possible_duplicates.xlsx")
summary_path = os.path.join(OUTPUT_FOLDER, "summary.xlsx")
for path in [problems_path, possible_path, summary_path]:
    if os.path.exists(path):
        os.remove(path)

files = glob.glob(os.path.join(INPUT_FOLDER, "*.xlsx"))
files = [f for f in files if not os.path.basename(f).startswith("~$")]

if len(files) == 0:
    print("No Excel files found in the folder:", INPUT_FOLDER)
else:
    all_data = []
    for f in files:
        if HAS_HEADER:
            df = pd.read_excel(f)
            first_row = 2
        else:
            df = pd.read_excel(f, header=None, names=COLUMN_NAMES)
            first_row = 1

        df.columns = df.columns.astype(str).str.strip()

        needed = TEXT_COLUMNS + NUMBER_COLUMNS
        missing = [c for c in needed if c not in df.columns]
        if missing:
            raise SystemExit("ERROR in file " + os.path.basename(f) +
                             ": columns not found: " + str(missing) +
                             " | columns in this file: " + str(list(df.columns)))

        df["Source"] = os.path.basename(f)
        df["Excel Row"] = df.index + first_row
        all_data.append(df)

    combined = pd.concat(all_data, ignore_index=True)
    DATA_COLUMNS = [c for c in combined.columns if c not in ["Source", "Excel Row"]]
    rows_before = len(combined)

    # 1. Remove blank rows
    combined = combined.dropna(subset=DATA_COLUMNS, how="all")
    blank_removed = rows_before - len(combined)

    # 2. Clean the text (before comparing rows)
    for col in TEXT_COLUMNS:
        combined[col] = combined[col].str.strip()
    for col in TITLE_COLUMNS:
        combined[col] = combined[col].str.title()
    for col in LOWER_COLUMNS:
        combined[col] = combined[col].str.lower()

    # 3. Convert number columns and report what is not a number
    problem_tables = []
    for col in NUMBER_COLUMNS:
        original = combined[col].copy()
        combined[col] = pd.to_numeric(original, errors="coerce")
        mask = original.notna() & combined[col].isna()
        found = combined[mask][["Source", "Excel Row"]].copy()
        found["Column"] = col
        found["Original Value"] = original[mask]
        problem_tables.append(found)

    bad_rows = pd.concat(problem_tables) if problem_tables else pd.DataFrame()

    if len(bad_rows) > 0:
        print("WARNING:", len(bad_rows), "value(s) are not numbers")
        print(bad_rows)
        bad_rows.to_excel(problems_path, index=False)
        print("Problem report saved to:", problems_path)

    # 4. Remove exact duplicates
    rows_before_dup = len(combined)
    combined = combined.drop_duplicates(subset=DATA_COLUMNS)
    duplicates_removed = rows_before_dup - len(combined)
    combined = combined.reset_index(drop=True)

    # 5. Flag possible duplicates for the customer to review
    possible = combined[combined.duplicated(subset=KEY_COLUMNS, keep=False)]
    possible = possible.sort_values(KEY_COLUMNS)
    if len(possible) > 0:
        possible[["Source", "Excel Row"] + DATA_COLUMNS].to_excel(possible_path, index=False)
        print("NOTE:", len(possible), "rows share a name and class with another row")
        print("Review them in:", possible_path)

    # 6. Save the clean file
    out_path = os.path.join(OUTPUT_FOLDER, OUTPUT_FILE)
    combined[DATA_COLUMNS].to_excel(out_path, index=False)
    
    summary = pd.DataFrame({
        "Item": [
            "Files read",
            "Rows before cleaning",
            "Blank rows removed",
            "Duplicate rows removed",
            "Rows after cleaning",
            "Values that are not numbers",
            "Rows to review (possible duplicates)",
        ],
        "Value": [
            len(files),
            rows_before,
            blank_removed,
            duplicates_removed,
            len(combined),
            len(bad_rows),
            len(possible),
        ],
    })
    summary.to_excel(summary_path, index=False)

    print("Files read:", len(files))
    print("Rows before cleaning:", rows_before)
    print("Blank rows removed:", blank_removed)
    print("Duplicate rows removed:", duplicates_removed)
    print("Rows after cleaning:", len(combined))
    print("Saved to:", out_path)