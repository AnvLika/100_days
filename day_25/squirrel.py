import pandas as pd

data = pd.read_csv("Squirrel_Data_20260415.csv")
count_color = data["Primary Fur Color"].value_counts()

data_s = count_color.reset_index()
data_s.columns = ["Fur Color", "Count"]
print(data_s)
data_s.to_csv("sq.csv", index=False)
'''
Количество серых белок	len(data[data["Primary Fur Color"] == "Gray"])
Проверка уникальных цветов	data["Primary Fur Color"].unique()
Удаление пустых значений	data.dropna(subset=["Primary Fur Color"])'''