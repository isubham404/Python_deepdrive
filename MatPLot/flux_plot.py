import matplotlib.pyplot as plt 

x = [0.8,0.78,0.74,0.7,0.66,0.64,0.62,0.6,0.58,0.54]
y = [1278,1350,1551,1634,1786,1970,2122,2243,2395,2589]

plt.plot(x,y,
         marker ='o',color = 'red'
         )

plt.xlabel("Field Current")
plt.ylabel("Speed in RPM ")

plt.title("Flux control Method")
plt.grid(True)

plt.show()