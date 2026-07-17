import matplotlib.pyplot as plt
scores =[87,45,66,53,89,65,45,78,76,43,56,78,98,54,67,82,71,62,49]
plt.hist(scores,bins=5,color="blue",edgecolor="black")
plt.title("Scores")
plt.show()