import matplotlib.pyplot as plt
gdp_values = [38.616, 45.681, 49.932, 46.619, 50.612, 50.607, 51.827, 54.171, 62.385, 65.42, 65.276, 74.158, 79.338, 83.969, 84.642, 98.917, 103.296, 101.848, 101.381, 96.008, 348.52, 300.43, 374.89, 337.91, 338.237]
years = [1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2021, 2020, 2022, 2023, 2024]
plt.plot(gdp_values,years,color="orange",marker="o",label="GDP in billion US Dolars")
plt.grid(linestyle="--",linewidth=2)
plt.legend(loc="upper left",fontsize=16)
plt.xlabel('GDP in billion')
plt.ylabel("GDP per year")
plt.tight_layout()
plt.savefig("Pakistan_gdp.jpg",dpi=300,bbox_inches='tight')
plt.show()