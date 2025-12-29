import pandas as pd

df = pd.read_csv("ecommerce_data.csv")

# 查看前几行
print(df.head())

# 基本信息
print(df.info())

# 描述统计
print(df.describe())