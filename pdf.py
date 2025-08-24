import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as st
import statistics as stat

mu = 169.5
sigma = 3.9
x = np.linspace(-3 * sigma + mu, 3 * sigma + mu, 200)
probf = st.norm(mu, sigma)

plt.plot(x, probf.pdf(x))
plt.axhline(0)
plt.vlines(x=mu, ymin=0, ymax=probf.pdf(mu), ls="--", color="r")
plt.fill_between(
    x,
    probf.pdf(x),
    0,
    where=(x >= mu + 6) | (x <= mu - 6),
    color="r",
    label="rejection",
)
plt.xticks([mu - 6, mu + 6], [f"{mu-6}", f"{mu+6}"])
plt.box(False)
plt.annotate(f"{mu}", (mu, 0), (mu, 0.05), arrowprops=dict(arrowstyle="->"))
plt.box(False)
plt.yticks([], [])
plt.legend()
plt.show()
print(probf.cdf(150))
print(st.norm.cdf(2.3076923076923075))
print(st.norm.pdf(2.31))
print(st.norm.ppf(0.975))
# print([160] * len(x))
# print(probf.pdf([160] * len(x)))
