import pandas as pd
import matplotlib.pylab as plt 

df = pd.read_csv("sportsFile.csv")
df.plot()
plt.show()
