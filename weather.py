import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

excel_file = "ALL DATA EXTRACT UPDATE.xlsx"


class Weather:
    def __init__(self, town):
        self.town = town
        self.data = pd.read_excel(excel_file, town)
        self.clean_data()

    def clean_data(self):
        self.data["Solar Irradiance (MJ/m^2/day)"] = [
            np.nan if x < 0 else x for x in self.data["Solar Irradiance (MJ/m^2/day)"]
        ]
        self.data.fillna(
            {
                "Solar Irradiance (MJ/m^2/day)": self.data[
                    "Solar Irradiance (MJ/m^2/day)"
                ].mean()
            },
            inplace=True,
        )
        self.data["TIME"] = self.data["TIME"].apply(lambda x: str(x))

        self.data["Year"] = list(map(lambda x: x.split("-")[0], self.data["TIME"]))
        self.data["Month"] = list(map(lambda x: x.split("-")[1], self.data["TIME"]))
        self.data.drop(
            columns=["TIME", "LAT", "LON", "LOCATION (STATION)"], inplace=True
        )

        self.months = self.data.groupby(["Year", "Month"]).mean()
        self.yearly = self.data.drop(columns="Month").groupby("Year").mean()

    def plot_yearly(self):
        years = self.yearly.index
        features = self.yearly.columns
        colors = ["r", "g", "k", "b", "m", "c", (0.25, 0.5, 0.25)]
        for feature, color in zip(features, colors):
            self.yearly.plot(
                kind="bar",
                y=feature,
                title=f"{feature} from {years[0]}-{years[-1]} in {self.town}",
                ylabel=feature,
                color=color,
                legend=None,
                figsize=(14, 8),
            )
