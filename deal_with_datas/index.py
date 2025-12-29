import pandas as pd
import matplotlib.pyplot as plt

# 读取数据
df = pd.read_csv("ecommerce_data.csv")
df['visit_time'] = pd.to_datetime(df['visit_time'])
df['amount'] = df['amount'].astype(float)
df['day'] = df['visit_time'].dt.date

# 每日汇总
daily = df.groupby('day')['amount'].sum().reset_index()

# 设置字体（mac 可用 Arial Unicode MS）
plt.rcParams['font.family'] = 'Arial Unicode MS'

# 绘图
plt.figure(figsize=(10, 6))
plt.plot(daily['day'], daily['amount'], marker='o')

# ✅ 设置刻度为日期而非时间
plt.gca().xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter('%Y-%m-%d'))
plt.xticks(rotation=30)

plt.title("每日销售金额趋势")
plt.xlabel("日期")
plt.ylabel("销售金额")
plt.grid(True)
plt.tight_layout()
plt.show()
