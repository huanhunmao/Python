import threading
import requests

from concurrent.futures import ThreadPoolExecutor

def fetch(url):
    print(f"抓取 {url}")
    return requests.get(url).status_code

urls = [
    "https://www.baidu.com",
    "https://www.zhihu.com",
    "https://juejin.cn"
]

with ThreadPoolExecutor(max_workers=3) as executor:
    results = executor.map(fetch, urls)

for code in results:
    print("返回状态码：", code)