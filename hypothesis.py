import scipy.stats as st
import matplotlib.pyplot as plt
import numpy as np


# Z- Distribution test class
class ZTest:
    """
    Class of hypothesis test about mean

    """

    def __init__(
        self,
        mu: float,
        sigma: float,
        ho_mean: float,
        pop_size: float,
        cl: float,
        type: str,
    ):
        if type not in ["right", "left", "two"]:
            raise Exception("Type must either be right,left or two")
        self.mu = mu
        self.sigma = sigma
        self.cl = cl
        self.ho_mean = ho_mean
        self.pop_size = pop_size
        self.sl = 1 - cl
        self.type = type
        self.parameters()

    def parameters(self):
        self.nf = st.norm(self.mu, self.sigma)
        self.z_statistic = (self.mu - self.ho_mean) / (
            self.sigma / np.sqrt(self.pop_size)
        )
        p = st.norm.cdf(abs(self.z_statistic))
        if self.type == "right":
            self.p_value = p
            self.sl = self.sl / 2

        if self.type == "left":
            self.p_value = 1 - p
            self.sl = self.sl / 2
        if self.type == "two":
            self.p_value = 2 * (1 - p)

        area = (1 + self.cl) / 2
        self.critical_value = st.norm.ppf(area)

    def plot(self):
        mu = 0
        sigma = 1
        x = np.linspace(mu - 6 * sigma, mu + 6 * sigma, 200)

        nf = st.norm(mu, sigma)
        plt.plot(x, nf.pdf(x), "m", lw=2)
        if self.type == "right":
            self.shaded(x, nf, x >= mu + self.critical_value)
            self.z_line(mu, "k", 1)
            plt.xticks(
                [mu, mu + self.critical_value],
                [f"{mu}", f"{(mu+self.critical_value):.2f}"],
            )
            self.decorate(mu, 1)
        if self.type == "left":
            self.shaded(x, nf, x <= mu - self.critical_value)
            self.z_line(mu, "k", -1)
            plt.xticks(
                [mu - self.critical_value, mu],
                [f"{round(mu-self.critical_value,2)}", f"{mu}"],
            )
            self.decorate(mu, -1)
        if self.type == "two":
            self.shaded(
                x, nf, (x >= mu + self.critical_value) | (x <= mu - self.critical_value)
            )

            self.z_line(mu, "k", 1)
            self.z_line(mu, "k", -1)
            self.decorate(mu, 1)
            plt.xticks(
                [mu - self.critical_value, mu, mu + self.critical_value],
                [
                    f"{round(mu-self.critical_value,2)}",
                    f"{mu}",
                    f"{round(mu+self.critical_value,2)}",
                ],
            )
            self.decorate(mu, -1)
        plt.axhline(0, color="k")
        plt.vlines(x=mu, ymin=0, ymax=nf.pdf(mu), ls=":", color="r")
        plt.box(False)
        plt.yticks([], [])
        plt.legend()
        # plt.show()

    def decorate(self, mu, factor):
        plt.annotate(
            f"$Z_c=\;${mu+factor*abs(self.z_statistic):.2f}",
            xy=(mu + factor * abs(self.z_statistic), 0.1),
            xytext=(mu + factor * abs(self.z_statistic) + 1.5 * factor, 0.15),
            arrowprops=dict(arrowstyle="->"),
        )

    def z_line(self, mu, col, factor):
        plt.vlines(
            x=mu + factor * abs(self.z_statistic),
            ymin=0,
            ymax=0.15,
            ls="-.",
            color=col,
        )

    def shaded(self, x, nf, cond):
        plt.fill_between(
            x,
            nf.pdf(x),
            0,
            where=cond,
            color="r",
            alpha=0.65,
            label="rejection area",
        )

    def __str__(self):
        return f"\n\
            significant level = {self.sl:.2f}\n\
            z-statistic = {self.z_statistic:.2f}\n\
            critical value = {self.critical_value:.2f}\n\
            p-value = {self.p_value:.6f}\n\
            {self.rejection_status()}"

    def rejection_status(self):
        if abs(self.z_statistic) > abs(self.critical_value):
            return "Reject Null hypothesis"
        else:
            return "Failed to reject Null hypothesis"
