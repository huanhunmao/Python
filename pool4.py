import threading
import requests
import os

img_urls = [
    "https://picsum.photos/300/300",
    "https://picsum.photos/400/400",
    "https://picsum.photos/500/500"
]

os.makedirs("imgs", exist_ok=True)


def download_img(i, url):
    r = requests.get(url)
    with open(f"imgs/img_{i}.jpg", "wb") as f:
        f.write(r.content)
    print(f"✅ 下载完成：img_{i}.jpg")


threads = []
for i, u in enumerate(img_urls):
    t = threading.Thread(target=download_img, args=(i, u))
    threads.append(t)
    t.start()

for t in threads:
    t.join()
