from modules.data_loader import DataLoader
from modules.analyzer import HousingAnalyzer
from modules.predictor import Predictor
from modules.visualizer import Visualizer
from modules.report_generator import ReportGenerator
from app_controller import AppController

if __name__ == "__main__":  # only run the app when this file is run directly
    # This the housing data from gov.uk
    CSV_PATH = "data/UK-HPI-full-file-2025-04.csv"

    app = AppController(    # calls the objects in the right order
        loader=DataLoader(CSV_PATH),    # creating 5 objects, which are the stages in the pipeline
        analyzer=HousingAnalyzer(),
        predictor=Predictor(),
        visualizer=Visualizer(),
        reporter=ReportGenerator(),
    )

    app.run(region="Shetland Islands", property_type=None, forecast_months=8) # change the filters to what you want
