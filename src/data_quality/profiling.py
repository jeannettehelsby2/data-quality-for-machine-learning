import pandas as pd


class DataProfiler:

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def overview(self) -> dict:

        return {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "total_cells": self.df.size,
            "memory_bytes": (self.df.memory_usage(deep=True).sum)
        }

    def schema(self) -> pd.DataFrame:

        return pd.DataFrame({
            "column_name": self.df.columns.tolist(),
            "column_position": range(len(self.df.columns)),
            "data_type": self.df.dtypes.astype(str).tolist(),
            "has_missing": self.df.isna().any().tolist()
        })

    def missing_values(self) -> pd.DataFrame:

        return pd.DataFrame({
            "column_name": self.df.columns.tolist(),
            "total_count": len(self.df),
            "missing_count": self.df.isna().sum().tolist(),
            "missing_pct": (self.df.isna().mean() * 100).tolist(),
            "non_null_count": self.df.count().tolist()
        })

    def uniqueness(self)-> pd.DataFrame:

        unique_count = self.df.nunique()
        non_null_count = self.df.count()

        return pd.DataFrame({
            "column_name": self.df.columns.tolist(),
            "unique_count": unique_count.tolist(),
            "non_null_count": non_null_count.tolist(),
            "unique_pct": (
                unique_count / non_null_count * 100
            ).tolist(),
            "is_unique": (unique_count == len(self.df)).tolist()
        })
 

    def duplicates(self, subset: list[str] | None = None) -> dict:
        """Return duplicate record statistics."""

        total_count = len(self.df)
        duplicate_count = int(self.df.duplicated(subset=subset).sum())

        return {
            "total_count": total_count,
            "duplicate_count": duplicate_count,
            "duplicate_pct": (
                duplicate_count / total_count * 100
                if total_count else 0.0
            ),
            "distinct_count": total_count - duplicate_count
        }

    
    def numeric_summary(self) -> pd.DataFrame:
        """Generate descriptive statistics for numerical columns."""

        numeric_df = self.df.select_dtypes(include="number")

        if numeric_df.shape[1] == 0:
            return pd.DataFrame()

        return numeric_df.describe().T

    

    def categorical_summary(self) -> pd.DataFrame:
        """Generate descriptive statistics for categorical columns."""

        categorical_df = self.df.select_dtypes(
            include=["object", "string", "category", "bool"]
        )

        if categorical_df.shape[1] == 0:
            return pd.DataFrame()

        return categorical_df.describe().T
    

    def text_summary(self) -> pd.DataFrame:
        """Generate text-level statistics for string columns."""

        results = []

        for column in self.df.select_dtypes(
            include=["object", "string", "category"]
        ).columns:

            series = self.df[column].astype("string")
            lengths = series.str.len()

            results.append({
                "column_name": column,
                "min_length": lengths.min(),
                "max_length": lengths.max(),
                "avg_length": lengths.mean(),
                "empty_count": (series == "").sum(),
                "blank_count": (series.str.strip() == "").sum(),
                "whitespace_count": (
                    series != series.str.strip()
            ).sum()
        })

        return pd.DataFrame(results)

    def correlations(self, method: str = "pearson") -> pd.DataFrame:
        """Calculate correlations between numerical columns."""

        numeric_df = self.df.select_dtypes(include="number")
        return numeric_df.corr(method=method)

    def profile(self) -> dict:
        """Generate a comprehensive dataset profile."""

        return {
            "overview": self.overview(),
            "schema": self.schema(),
            "missing_values": self.missing_values(),
            "uniqueness": self.uniqueness(),
            "duplicates": self.duplicates(),
            "numeric_summary": self.numeric_summary(),
            "categorical_summary": self.categorical_summary(),
            "text_summary": self.text_summary(),
            "correlations": self.correlations()
        }