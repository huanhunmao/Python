import tkinter as tk
from tkinter import ttk, filedialog
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
import threading
import random

# 代理池（可扩展为自动爬取代理）
PROXY_LIST = [
    "http://110.42.3.142:8888",
    "http://123.57.61.16:8118",
    "http://218.64.122.99:7302"
]

class SpiderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python 多线程网页爬虫 (关键词 + 图片数 + 代理)")
        self.results = []
        self.stop_flag = False
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="输入多个网址（每行一个）：").pack(anchor='w', padx=10)
        self.text_input = tk.Text(self.root, height=10)
        self.text_input.pack(fill='both', padx=10, pady=5)

        tk.Label(self.root, text="关键词过滤（可选）：").pack(anchor='w', padx=10)
        self.keyword_entry = tk.Entry(self.root)
        self.keyword_entry.pack(fill='x', padx=10)

        self.start_button = tk.Button(self.root, text="开始爬取", command=self.start_scrape)
        self.start_button.pack(pady=5)

        self.stop_button = tk.Button(self.root, text="停止爬取", command=self.stop_scrape)
        self.stop_button.pack(pady=5)

        self.progress = ttk.Progressbar(self.root, length=400, mode='determinate')
        self.progress.pack(pady=5)

        self.status_text = tk.StringVar()
        self.status_text.set("等待开始")
        self.status_label = tk.Label(self.root, textvariable=self.status_text)
        self.status_label.pack(pady=5)

        self.output_text = tk.Text(self.root, height=15, bg="#1e1e1e", fg="#00ff00")
        self.output_text.pack(fill='both', padx=10, pady=5)

    def stop_scrape(self):
        self.stop_flag = True
        self.status_text.set("⛔ 正在停止...")

    def start_scrape(self):
        self.stop_flag = False
        self.output_text.delete('1.0', tk.END)
        self.results.clear()

        urls = self.text_input.get("1.0", tk.END).strip().splitlines()
        if not urls:
            self.status_text.set("❌ 未提供网址")
            return

        self.progress["value"] = 0
        self.progress["maximum"] = len(urls)
        self.status_text.set("开始爬取中...")

        threading.Thread(target=self.scrape_urls, args=(urls,), daemon=True).start()

    def scrape_urls(self, urls):
        keyword = self.keyword_entry.get().strip()
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = [executor.submit(self.fetch_with_proxy, url, keyword) for url in urls]
            for i, future in enumerate(futures):
                if self.stop_flag:
                    break
                result = future.result()
                self.results.append(result)
                self.output_text.insert(tk.END, result + "\n")
                self.progress["value"] = i + 1
                self.root.update_idletasks()

        self.status_text.set("✅ 爬取完成" if not self.stop_flag else "⛔ 已手动停止")

    def fetch_with_proxy(self, url, keyword):
        try:
            proxy = random.choice(PROXY_LIST)
            proxies = {"http": proxy, "https": proxy}
            resp = requests.get(url, timeout=10)
            soup = BeautifulSoup(resp.text, "html.parser")
            title = soup.title.string.strip() if soup.title else "无标题"
            images = soup.find_all("img")
            img_count = len(images)

            if keyword and keyword.lower() not in soup.text.lower():
                return f"[跳过] {url} → 不含关键词“{keyword}”"

            return f"[成功] {url} → 标题：{title}，图片数：{img_count}"

        except Exception as e:
            return f"[失败] {url} → {str(e)}"

if __name__ == '__main__':
    root = tk.Tk()
    app = SpiderGUI(root)
    root.mainloop()
