import matplotlib.pyplot as plt
month=[1,2,3,4]
sales=[1000,1500,1200,1800]
plt.plot(month,sales,color="blue",linestyle="--",linewidth=1,marker="o",label="Sales per month")
plt.xlabel('Month')
plt.ylabel('Sales per month')
plt.title('Monthly sales data')
plt.legend(loc="upper left",fontsize=12)
plt.grid(color="grey",linestyle=":",linewidth=2)
plt.xlim(1,4)
plt.xticks([1,2,3,4],["M1","M2","M3","M4"])
plt.savefig('line_graph.jpg',dpi=300,bbox_inches="tight")
plt.show()