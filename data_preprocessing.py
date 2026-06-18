import pandas as pd

# Sample Car Dataset

data = {
    "Year": [2018, 2020, 2017, 2022, 2019],
    "Kilometers_Driven": [50000, 20000, 70000, 10000, 40000],
    "Price": [500000, 800000, 450000, 1200000, 650000]
}

df = pd.DataFrame(data)

print(df)

df.to_csv(
    "car_data.csv",
    index=False
)

print("Dataset Saved Successfully")