import pandas as pd
from data_quality.profiling import DataProfiler
from data_quality.validator import DataValidator
from data_quality.cleansing import DataCleaner
from data_quality.preprocessing import DataPreprocessor
from sklearn.model_selection import train_test_split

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

print("\n--- ML Preprocessing ---")

categorical_columns = [
    "location",
    "grade",
    "highest_qualification_level"
]

preprocessor = DataPreprocessor(
    numeric_columns=[],
    categorical_columns=categorical_columns
)

X = cleaned_df[categorical_columns]

# Ensure missing values are compatible with Scikit-learn
X = X.astype(object).where(X.notna(), float("nan"))

# Split the dataset
X_train, X_test = train_test_split(
    X,
    test_size=0.2,
    random_state=42
)

# Fit and transform training data
X_train_processed = preprocessor.fit_transform(X_train)

# Transform test data
X_test_processed = preprocessor.transform(X_test)

# Display results
print("Training shape:", X_train_processed.shape)
print("Testing shape:", X_test_processed.shape)
print("Feature names:", preprocessor.get_feature_names())