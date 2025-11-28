from pathlib import Path
import pandas as pd
from matplotlib.figure import Figure
from typing import Optional

class AppController:
    def __init__(   # runs automatically when you create an object
        self,
        loader,
        analyzer, 
        predictor, 
        visualizer, 
        reporter, 
        artifacts_dir: str = "artifacts",
    ):
        self.loader = loader    # every object is assigned
        self.analyzer = analyzer
        self.predictor = predictor
        self.visualizer = visualizer
        self.reporter = reporter
        self.artifacts = Path(artifacts_dir)
        self.artifacts.mkdir(parents=True, exist_ok=True)

    def run(self, region, property_type=None, forecast_months=6):

        raw_data = self.loader.load_data()   # load the raw data

        clean_data = self.analyzer.clean_data(raw_data)    # clean the data
        features_data = self.analyzer.add_features(clean_data)   # build any extra columns i need 
        

        if property_type:   # applies region and property type the filters
            long_df = self.analyzer.reshape_prices(features_data) # reshapes the prices from wide format into long format
            region_data = long_df[(long_df["RegionName"] == region) & (long_df["PropertyType"] == property_type)].copy()
        else:
            # just use the overall average price when no property type is selected
            region_data = features_data[features_data["RegionName"] == region][["Date", "RegionName", "AveragePrice"]].copy()
            region_data = region_data.rename(columns={"AveragePrice": "Price"})

        if region_data.empty:
            raise ValueError("No data for this region / property type, nothing to do.")    # a clear crash error if necessary

        # turn dates into a simple time index for the model
        region_data = region_data.sort_values("Date")
        region_data["t"] = range(len(region_data))
        time_values = region_data[["t"]].values
        price_values = region_data["Price"].values

        # split last 6 points for validation if available
        if len(region_data) > 6:
            val_start = len(region_data) - 6
        else:
            val_start = len(region_data)  # no validation, just train on everything

        # train the model and optionally check how bad/good it is
        time_train, price_train = time_values[:val_start], price_values[:val_start]
        time_val, price_val = time_values[val_start:], price_values[val_start:]

        self.predictor.train(time_train, price_train)
        metrics = self.predictor.validate(time_val, price_val) if len(time_val) else {"MAE": None, "RMSE": None}

        # build future time steps and ask the model for predictions
        last_t = int(region_data["t"].iloc[-1])
        time_future = [[t] for t in range(last_t + 1, last_t + 1 + forecast_months)]
        price_future = self.predictor.forecast(time_future)

        future_dates = pd.date_range(
            region_data["Date"].iloc[-1] + pd.offsets.MonthBegin(),
            periods=forecast_months, 
            freq="MS"
        )
        forecasts_table = pd.DataFrame({
            "Date": future_dates,
            "Region": region,
            "PropertyType": property_type,
            "PredictedPrice": price_future,
        })

        # create a simple line chart for the trend
        plot_df = region_data.rename(columns={"RegionName": "Region"})
        trend_figure: Figure = self.visualizer.trend_line(
            plot_df[["Date", "Region", "Price"]],
            f"Trend – {region}" + (f" / {property_type}" if property_type else "")
        )
        trend_path = self.artifacts / "trend.png"
        trend_figure.savefig(trend_path, bbox_inches="tight")


        # collect a few summary stats
        summary = {
            "rows_loaded": len(raw_data),
            "rows_clean": len(clean_data),
            "region": region,
            "property_type": property_type,
        }

        # generate the HTML report
        self.reporter.compile(summary=summary, figures=[trend_figure], metrics=metrics, forecasts=forecasts_table)
        report_path = self.reporter.export(str(self.artifacts / "report.html"))
        csv_path = self.reporter.export_csv(forecasts_table, str(self.artifacts / "forecasts.csv"))

        # confirmation
        print(f"Saved: {trend_path}")
        print(f"Saved: {report_path}")
        print(f"Saved: {csv_path}")
