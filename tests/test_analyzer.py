import pandas as pd
import numpy as np
from modules.analyzer import HousingAnalyzer


def make_base_df():
    # small sample table similar to the real data
    return pd.DataFrame({
        "Date": pd.to_datetime(
            pd.Series(["2024-01-01", "2024-02-01", None], dtype="object"),
            errors="coerce",
        ),
        "RegionName": ["London", " London ", "Manchester"],
        "AveragePrice": [500000, 505000, np.nan],
        # Prices split by property type (wide format)
        "DetachedPrice": [800000, 810000, 400000],
        "SemiDetachedPrice": [600000, 605000, 300000],
        "TerracedPrice": [550000, 552000, 250000],
        "FlatPrice": [450000, 452000, 200000],
    })


def test_clean_drops_nans_and_strips_whitespace():
    df = make_base_df()
    analyzer = HousingAnalyzer()

    clean = analyzer.clean_data(df)

    # the last row should be dropped
    assert len(clean) == 2

    # region names should have no extra spaces
    assert list(clean["RegionName"]) == ["London", "London"]

    # expected columns should still exist
    for col in ["Date", "RegionName", "AveragePrice"]:
        assert col in clean.columns


def test_features_adds_year_month():
    df = make_base_df()
    analyzer = HousingAnalyzer()

    clean = analyzer.clean_data(df)
    feats = analyzer.add_features(clean)

    # should add year/month columns for easier grouping later
    assert "Year" in feats.columns
    assert "Month" in feats.columns

    # quick sanity check on the first row
    assert feats.loc[feats.index[0], "Year"] == 2024
    assert feats.loc[feats.index[0], "Month"] == 1
