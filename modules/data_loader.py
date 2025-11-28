import pandas as pd

REQUIRED_COLS = {"Date", "RegionName", "AveragePrice"}  # the minimum the datset MUST have

class DataLoadError(Exception):
    """Raised when the dataset cannot be loaded or validated."""

class DataLoader:
    def __init__(self, filepath: str):
        self.filepath = filepath

    # loads the CSV, catches missing files, validates the schema
    def load_data(self) -> pd.DataFrame:
        try:
            df = pd.read_csv(self.filepath)
        except FileNotFoundError as e:
            raise DataLoadError(f"File not found: {self.filepath}") from e
        self.validate_schema(df)
        return df

    # checks essential columns, date formats, and normalises
    def validate_schema(self, df: pd.DataFrame) -> None:
        missing = REQUIRED_COLS - set(df.columns)
        if missing:
            raise DataLoadError(f"Missing required columns: {sorted(missing)}")
        # light dtype normalisation
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce") # errors="coerce" means “turn bad dates into NaN”
        if df["Date"].isna().any():
            raise DataLoadError("Invalid dates detected.")

        df.rename(columns={"RegionName": "RegionName", "AveragePrice": "AveragePrice"}, inplace=True)