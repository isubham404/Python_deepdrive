import matplotlib.pyplot as plt 

x = [160,170,176,184,190,194,198,202,206]
y =[1143,1220,1248,1303,1325,1356,1391,1420,1453]

plt.plot(x,y,
         color='green',
         marker='o',
         linestyle = 'solid')

plt.xlabel("Armature Voltage")
plt.ylabel("Speed in RPM ")

plt.title("Armature Control Method")

plt.grid(True)

plt.show()