import matplotlib
matplotlib.use("Agg")  # use non-GUI backend for headless/test environments

import pandas as pd
import matplotlib.pyplot as plt


class Visualizer:
    # creating a line graph
    def trend_line(self, df: pd.DataFrame, title: str):
        fig, ax = plt.subplots()    # creates a blank sheet with axes
        for key, sub in df.groupby("Region"):   # allows multiple region lines on the same chart if needed
            sub = sub.sort_values("Date")   # sort by date
            ax.plot(sub["Date"], sub["Price"], label=key)   # plot a line of date vs price
        ax.set_title(title)
        ax.set_xlabel("Date")
        ax.set_ylabel("Price (£)")
        ax.legend(loc="best")
        return fig
