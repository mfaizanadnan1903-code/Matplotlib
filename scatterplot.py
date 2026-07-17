import matplotlib.pyplot as plt
hours =[1,2,3,4,5,6,7,8]
scores = [50,55,60,65,70,75,80,85]
plt.scatter(hours,scores,color="blue",marker="d",label="Class A")
hours2 = [2,4,6,8,9,10,11,12]
scores2 = [60,70,80,90,92,94,96,98]
plt.scatter(hours2,scores2,color="orange",marker="d",label="Class B")
plt.title('Scores per hour')
plt.xlabel('Hours studied')
plt.ylabel('Scores gained')
plt.grid(color="grey",linestyle=":")
plt.legend(loc="upper left",fontsize=12)
plt.show()