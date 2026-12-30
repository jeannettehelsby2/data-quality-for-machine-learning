import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import StandardScaler


class DataPreprocessor:

    def __init__(
        self,
        numeric_columns: list[str],
        categorical_columns: list[str]
    ):
        self.numeric_columns = numeric_columns
        self.categorical_columns = categorical_columns
        self.transformer = None

    def build_numeric_pipeline(self) -> Pipeline:
        return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ])

    def build_categorical_pipeline(self) -> Pipeline:
        
        return Pipeline([
        ("imputer", SimpleImputer(
            strategy="constant",
            fill_value="Unknown"
        )),
        ("encoder", OneHotEncoder(
            handle_unknown="ignore"
        ))
    ])

    def build_transformer(self) -> ColumnTransformer:

        return ColumnTransformer(
            transformers=[
                (
                    "numeric",
                    self.build_numeric_pipeline(),
                    self.numeric_columns
                ),
                (
                    "categorical",
                    self.build_categorical_pipeline(),
                    self.categorical_columns
                )
            ],
            remainder="drop"
        )   

    def fit(self, df: pd.DataFrame):
    
        self.transformer = self.build_transformer()
        self.transformer.fit(df)

        return self

    
    def transform(self, df: pd.DataFrame):

        if self.transformer is None:
                raise ValueError("Call fit() before transform()")

        return self.transformer.transform(df)

    def fit_transform(self, df: pd.DataFrame):
    
        self.transformer = self.build_transformer()
        return self.transformer.fit_transform(df)

    def get_feature_names(self) -> list[str]:

        if self.transformer is None:
            raise ValueError("Call fit() first")

        return self.transformer.get_feature_names_out().tolist()