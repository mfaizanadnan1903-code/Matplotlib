import matplotlib.pyplot as plt
region= ["North","South","East","West"]
per=[3000,2000,1500,1000]
plt.pie(per,labels=region,autopct="%1.1f%%",colors=["gold","skyblue","lightgreen","coral"])
plt.title("Revenue from all regions")
plt.show()