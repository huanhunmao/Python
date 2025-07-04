import pyautogui
import time

# 模拟打开记事本打字
time.sleep(3)  # 给你3秒切换窗口
pyautogui.write("python good", interval=0.1)
pyautogui.press("enter")

screenshot = pyautogui.screenshot()
screenshot.save("screenshot.png")

python good
