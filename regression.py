import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression


class Regression:
    def __init__(self, x: list[float], y: list[float]):
        self.x = np.array(x)
        self.y = np.array(y)
        self.create_table()
        self.calculate()

    def create_table(self) -> None:
        xm = self.x.mean()
        ym = self.y.mean()
        df = pd.DataFrame({"x": self.x, "y": self.y})
        df["xy"] = df["x"] * df["y"]
        df["x^2"] = df["x"] ** 2
        df["y^2"] = df["y"] ** 2
        df["x-xm"] = df["x"] - xm
        df["y-ym"] = df["y"] - ym
        df["(x-xm)(y-ym)"] = df["x-xm"] * df["y-ym"]
        df["(x-xm)^2"] = df["x-xm"] ** 2
        self.table = df

    def calculate(self) -> None:
        x = self.x.reshape(-1, 1)
        y = self.y.reshape(-1, 1)

        model = LinearRegression()
        model.fit(x, y)
        self.b = model.coef_[0][0]
        self.a = model.intercept_[0]
        self.sum_x = self.table["x"].sum()
        self.sum_y = self.table["y"].sum()
        self.sum_x2 = self.table["x^2"].sum()
        self.sum_y2 = self.table["y^2"].sum()
        self.sum_xy = self.table["xy"].sum()

    def __str__(self):
        return f"b = {self.b}\na = {self.a}\nsum_x = {self.sum_x}\nsum_y = {self.sum_y}\nsum_xy = {self.sum_xy}\nsum_x2 = {self.sum_x2}\nsum_y2 = {self.sum_y2}"
