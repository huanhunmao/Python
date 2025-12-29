import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ecommerce_data.csv")
df['visit_time'] = pd.to_datetime(df['visit_time'])
df['amount'] = df['amount'].astype(float)
df['day'] = df['visit_time'].dt.date

def get_insights(df):
    top_day = df.groupby('day')['amount'].sum().idxmax()
    best_device = df.groupby('device')['amount'].mean().idxmax()
    best_source = df.groupby('source')['amount'].mean().idxmax()

    return {
        "收入最高日期": str(top_day),
        "最高消费设备": best_device,
        "最值钱渠道": best_source
    }


insights = get_insights(df)
for key, value in insights.items():
    print(f"{key}：{value}")


with open("report.txt", "w") as f:
    for k, v in insights.items():
        f.write(f"{k}: {v}\n")


plt.figure(figsize=(10,6))
sns.lineplot(data=daily_income)
plt.title("每日销售额走势")
plt.savefig("daily_income.png")