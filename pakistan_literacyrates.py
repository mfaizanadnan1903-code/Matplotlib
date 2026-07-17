import matplotlib.pyplot as plt
literacy_rates = [
    # No data available for 1980-2018
    57.00,  # 2018
    58.00,  # 2019
    60,     # 2023 (approx.)
    62      # 2024 (approx.)
]
years = [
    # No data available for 1980-2018
    2018,
    2019,
    2023,
    2024
]
plt.plot(literacy_rates,years,color="blue",marker="d",label="Literacy rates")
plt.grid(linestyle="--",linewidth=2)
plt.legend(loc="upper left",fontsize=16)
plt.xlabel('Literacy percentages')
plt.ylabel("Literacy rates per year")
plt.tight_layout()
plt.savefig("Pakistan_literacy_rates.jpg",dpi=300,bbox_inches='tight')
plt.show()