import matplotlib.pyplot as plt
products = ["A","B","C","D"]
sales = [1000,1500,800,1200]
plt.bar(products,sales,color='orange',label="All 4 products sales")
#width=val
#plt.barh for horizontal view
plt.title("Products sales")
plt.legend(loc="upper left",fontsize=12)
plt.xlabel('Products')
plt.ylabel('Sales per product')
plt.grid(color="orange",linestyle="--")
plt.show()