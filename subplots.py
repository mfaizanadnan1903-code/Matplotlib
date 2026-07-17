import matplotlib.pyplot as plt
x=[1,2,3,4]
y=[10,20,15,25]
'''
plt.subplot(1,2,1)
plt.plot(x,y)
plt.subplot(1,2,2)
plt.bar(x,y)
plt.tight_layout()
plt.show()
'''
#second method
fig, ax= plt.subplots(1,2)
ax[0].plot(x,y,color="blue",label="Line plot")
ax[0].set_title('Line plot')
ax[0].legend(loc="upper left",fontsize=12)
ax[1].bar(x,y,color="orange",label="Bar chart")
ax[1].set_title('Bar chart')
ax[1].legend(loc="upper left",fontsize=12)
plt.suptitle('Comparison between 2 graphs')
plt.tight_layout()

plt.show()