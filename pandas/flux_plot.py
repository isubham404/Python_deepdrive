import pandas as pd
import matplotlib.pylab as plt

df = pd.read_csv("flux.csv")
df.plot()
plt.show()