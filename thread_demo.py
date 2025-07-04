import threading
import requests

urls = [
    "https://www.baidu.com",
    "https://juejin.cn",
    "https://zhihu.com",
    "https://python.org"
]

def fetch(url):
    print(f"🌐 开始抓取 {url}")
    resp = requests.get(url)
    print(f"✅ 完成 {url}，长度：{len(resp.text)}")

threads = []

for u in urls:
    t = threading.Thread(target=fetch, args=(u,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("🎉 所有任务完成")