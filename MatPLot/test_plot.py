import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [10,20,15,25,30]

plt.plot(x, y,
         color='red',
        #  marker='o',
         linestyle='--',
         linewidth=2)

plt.xlabel("Days")
plt.ylabel("Sales")
plt.title("Sales Report")

plt.grid(True)

plt.show()