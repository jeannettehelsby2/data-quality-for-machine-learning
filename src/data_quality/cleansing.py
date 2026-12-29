import pandas as pd

class DataCleaner:

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def standardise_column_names(self) -> pd.DataFrame:
        self.df.columns = (
            self.df.columns.str.strip()
            .str.lower()
            .str.replace(r"[^a-z0-9]+", "_", regex=True)
            .str.strip("_")
        )
        return self.df

    
    def rename_columns(self, mapping: dict[str, str]) -> pd.DataFrame:
        """Rename columns using a supplied mapping."""

        self.df = self.df.rename(columns=mapping)
        return self.df

    def normalise_text(self) -> pd.DataFrame:
        """Remove leading and trailing whitespace from text values."""

        text_columns = self.df.select_dtypes(
            include=["object", "string"]
        ).columns

        for column in text_columns:
            self.df[column] = self.df[column].map(
                lambda value: value.strip()
                if isinstance(value, str) else value
        )

        return self.df

    def replace_values(self, column: str, mapping: dict) -> pd.DataFrame:
        """Remove values."""

        self.df[column] = self.df[column].replace(mapping)
        return self.df

    def standardise_dates(self, columns: list[str], date_format: str) -> pd.DataFrame:
        for column in columns:
            self.df[column] = pd.to_datetime( self.df[column],
            format=date_format,
            errors="coerce"
            )

        return self.df

    
    def drop_columns(self, columns: list[str]) -> pd.DataFrame:
        """Remove specified columns from the dataset."""
        self.df = self.df.drop(columns=columns)
        return self.df
    

        
        
            


