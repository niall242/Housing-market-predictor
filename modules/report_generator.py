from typing import List, Dict
import pandas as pd

# creates a HTML file and a CSV of the forecasts
class ReportGenerator:
    def __init__(self):
        self._sections: list[str] = []  # each string is a HTML “section” that will be added to the report

    def compile(self, summary, figures, metrics, forecasts):
        self._sections.append("<h1>UK Housing Market – Summary</h1>")
        self._sections.append("<h2>Key Metrics</h2>")
        self._sections.append("<pre>" + repr(metrics) + "</pre>") # the mae
        self._sections.append("<h2>Top-line Stats</h2>")
        self._sections.append("<pre>" + repr(summary) + "</pre>")
        self._sections.append("<h2>Figures</h2><p>See exported PNGs.</p>")
        self._sections.append("<h2>Forecasts</h2>") 
        self._sections.append(forecasts.head(10).to_html(index=False))  # automatically creates table of next 10 predicitons

    def export(self, path: str = "report.html") -> str: # write HTML to disk
        html = "<html><body>"
        html += "".join(self._sections)
        html += "</body></html>"
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        return path

    def export_csv(self, forecasts: pd.DataFrame, path: str = "forecasts.csv") -> str:  # write forecasts to CSV
        forecasts.to_csv(path, index=False)
        return path
