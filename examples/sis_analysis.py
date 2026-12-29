import pandas as pd
from data_quality.profiling import DataProfiler
from data_quality.validator import DataValidator
from data_quality.cleansing import DataCleaner

df=pd.read_csv(
     "data/raw/SIS_Faculty-List.csv",
    encoding="cp1252"
)

profiler = DataProfiler(df)
print("\n--- Schema ---")
print(profiler.schema().to_string(index=False))

print("\n--- Missing Values ---")
print(profiler.missing_values().to_string(index=False))

print("\n--- Uniqueness ---")
print(profiler.uniqueness().to_string(index=False))

print("\n--- Duplicates ---")
print(profiler.duplicates())

print("\n--- Text Summary ---")
print(profiler.text_summary().to_string(index=False))

validator = DataValidator(df)

print("\n--- Validation ---")
print("Missing IDs:", len(validator.validate_missing_values("ID")))
print("Duplicate IDs:", len(validator.validate_uniqueness(["ID"])))
print("Invalid IDs:", len(validator.validate_pattern("ID", r"(?:LT\d{7}|\d{9})")))

print("\n--- Data Cleansing ---")

cleaner = DataCleaner(df)

cleaner.standardise_column_names()

cleaner.rename_columns({"divison": "division"})

cleaner.normalise_text()

cleaner.replace_values("id", {"0": pd.NA})

cleaner.replace_values(
    "highest_qualification_level",
    {"Ph.D": "Doctorate"}
)

cleaner.standardise_dates(
    ["join_date", "lwd"],
    "%d-%b-%y"
)

cleaned_df = cleaner.df

print(cleaned_df.shape)
print(cleaned_df.dtypes)
print("Missing IDs:", cleaned_df["id"].isna().sum())

print("\n--- Post-Cleansing Analysis ---")

cleaned_profiler = DataProfiler(cleaned_df)

print(cleaned_profiler.missing_values().to_string(index=False))
print(cleaned_profiler.uniqueness().to_string(index=False))
print(cleaned_profiler.text_summary().to_string(index=False))
print(cleaned_profiler.duplicates())

cleaned_df.to_csv(
    "data/preprocessed/SIS_Faculty-List_cleaned.csv",
    index=False
)