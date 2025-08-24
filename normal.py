from scipy import stats as st
import numpy as np
import matplotlib.pyplot as plt


mu = 0
sigma = 1
r = 160 / 255
g = 210 / 255
b = 160 / 255
plt.figure(facecolor=(r, g, b))
x = np.linspace(mu - 3 * sigma, mu + 3 * sigma, 200)
plt.plot(x, st.norm.pdf(x), "m", lw=2)
plt.box(False)
plt.show()
