import schedule
import time
from datetime import datetime, timedelta


def daily_report():
    today = datetime.now().strftime("%Y-%m-%d")
    with open(f"report_{today}.txt", "w") as f:
        f.write("✅ 今日完成事项：\n- 写博客\n- 复习算法\n- 提交 PR")

    print("📄 日报已生成")

# schedule.every().day.at("20:00").do(daily_report)

# 为了测试改成1分钟后生成 啊哈哈
next_minute = (datetime.now() + timedelta(minutes=1)).strftime("%H:%M")
schedule.every().day.at(next_minute).do(daily_report)
print(f"🕒 将在 {next_minute} 自动生成日报")

print("🕒 日报任务已启动")
while True:
    schedule.run_pending()
    time.sleep(1)