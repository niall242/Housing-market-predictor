import pandas as pd

class HousingAnalyzer:
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        df_copy = df.copy() # works on a copy so we dont mess up original

        required = ["Date", "RegionName", "AveragePrice"]
        df_copy = df_copy.dropna(subset=required)   # removes rows where date, region name os avg price are missing

        df_copy["RegionName"] = df_copy["RegionName"].astype(str).str.strip()   # tidy up the strings

        return df_copy

    # adds year and month columns
    def add_features(self, df: pd.DataFrame) -> pd.DataFrame:
        out = df.copy()
        out["Year"] = out["Date"].dt.year
        out["Month"] = out["Date"].dt.month
        return out

    def reshape_prices(self, df: pd.DataFrame) -> pd.DataFrame:
        out = df.copy()
        # take the separate price columns for each property type
        price_cols = ["DetachedPrice", "SemiDetachedPrice", "TerracedPrice", "FlatPrice"]
        present = [c for c in price_cols if c in out.columns]
        # convert from wide format to long format, which is neater
        long_df = out.melt(
            id_vars=["Date", "RegionName"],
            value_vars=present,
            var_name="PropertyTypeCol",
            value_name="Price"
        ).dropna(subset=["Price"])
         # map column names to cleaner labels
        mapping = {
            "DetachedPrice": "Detached",
            "SemiDetachedPrice": "SemiDetached",
            "TerracedPrice": "Terraced",
            "FlatPrice": "Flat",
        }
        long_df["PropertyType"] = long_df["PropertyTypeCol"].map(mapping).fillna(long_df["PropertyTypeCol"])
        return long_df[["Date", "RegionName", "PropertyType", "Price"]]
