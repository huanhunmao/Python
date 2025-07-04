import schedule
import time
from plyer import notification
from playsound import playsound
import threading

# 自定义任务函数
def remind_drink_water():
    print("💧 记得喝水！")
    notification.notify(
        title='喝水提醒',
        message='别忘了补充水分！',
        timeout=5
    )
    # 播放音效（可自定义提示音）
    threading.Thread(target=lambda: playsound("alert.mp3")).start()

def morning_report():
    print("📋 撰写日报时间到")
    notification.notify(
        title='工作提醒',
        message='请开始写日报吧！',
        timeout=5
    )

# 定义调度任务
schedule.every().hour.at(":00").do(remind_drink_water)     # 每小时整点提醒
schedule.every().day.at("9:00").do(morning_report)         # 每天 9 点提醒写日报

# 主循环
if __name__ == "__main__":
    print("🕒 定时任务助手已启动...")
    while True:
        schedule.run_pending()
        time.sleep(1)