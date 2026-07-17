import matplotlib.pyplot as plt
illiteracy_rates = [
    # Assuming illiteracy rate around 70-80% in the 1980s
    75,  # 1980 (approx.)
    73,  # 1985 (approx.)
    # No data available for 1990-2017
    43,  # 2018 (approx.)
    42,  # 2019 (approx.)
    40,  # 2020 (approx.)
    38,  # 2021 (approx.)
    37,  # 2022 (approx.)
    40,  # 2023 (approx.)
    38  # 2024 (approx.)
]
years = [
    1980,
    1985,
    2018,
    2019,
    2020,
    2021,
    2022,
    2023,
    2024
]
plt.plot(years,illiteracy_rates,color="orange",marker="o",label="Illiteracy rates")
plt.grid(linestyle="--",linewidth=2)
plt.legend(loc="upper left",fontsize=16)
plt.xlabel('Illiteracy percentages')
plt.ylabel("Illiteracy rates per year")
plt.tight_layout()
plt.savefig("Pakistan_illiteracy_rates.jpg",dpi=300,bbox_inches='tight')
plt.show()