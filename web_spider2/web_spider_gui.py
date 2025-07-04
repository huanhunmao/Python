import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import requests
from bs4 import BeautifulSoup

class WebSpiderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Python 多线程网页爬虫 GUI")

        self.urls = tk.StringVar()
        self.status_text = tk.StringVar()
        self.results = []
        self.stop_flag = False

        self.create_widgets()

    def create_widgets(self):
        # 输入框
        tk.Label(self.root, text="输入多个网址 (每行一个)：").pack(anchor='w', padx=10)
        self.url_text = tk.Text(self.root, height=10)
        self.url_text.pack(fill='x', padx=10)

        # 按钮组
        frame = tk.Frame(self.root)
        frame.pack(fill='x', pady=10)

        tk.Button(frame, text="开始爬取", command=self.start_scraping).pack(side='left', padx=5)
        tk.Button(frame, text="停止", command=self.stop_scraping).pack(side='left', padx=5)
        tk.Button(frame, text="保存结果", command=self.save_results).pack(side='left', padx=5)

        # 进度条
        self.progress = ttk.Progressbar(self.root, length=400, mode='determinate')
        self.progress.pack(pady=5)

        # 状态展示
        self.status_label = tk.Label(self.root, textvariable=self.status_text, fg="green", anchor='w')
        self.status_label.pack(fill='x', padx=10)

        # 输出内容框
        self.output_text = tk.Text(self.root, height=15, bg="#f5f5f5")
        self.output_text.pack(fill='both', padx=10, pady=5, expand=True)

    def start_scraping(self):
        self.results.clear()
        self.stop_flag = False
        urls = self.url_text.get("1.0", "end").strip().splitlines()
        if not urls:
            messagebox.showwarning("警告", "请输入至少一个网址")
            return

        self.progress["maximum"] = len(urls)
        self.progress["value"] = 0
        self.output_text.delete("1.0", tk.END)
        self.status_text.set("开始爬取...")

        threading.Thread(target=self.scrape_urls, args=(urls,), daemon=True).start()

    def scrape_urls(self, urls):
        for i, url in enumerate(urls):
            if self.stop_flag:
                break

            try:
                self.status_text.set(f"正在抓取第 {i + 1}/{len(urls)} 个：{url}")
                resp = requests.get(url, timeout=10)
                soup = BeautifulSoup(resp.text, "html.parser")
                title = soup.title.string.strip() if soup.title else "无标题"
                result = f"[{url}] → 标题：{title}"
                self.results.append(result)
                self.output_text.insert(tk.END, result + "\n")
            except Exception as e:
                self.output_text.insert(tk.END, f"[错误] {url} → {str(e)}\n")

            self.progress["value"] = i + 1
            self.root.update_idletasks()

        self.status_text.set("✅ 爬取完成" if not self.stop_flag else "⛔ 已手动停止")

    def stop_scraping(self):
        self.stop_flag = True
        self.status_text.set("正在停止...")

    def save_results(self):
        if not self.results:
            messagebox.showinfo("提示", "暂无结果可保存")
            return

        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n".join(self.results))
            messagebox.showinfo("保存成功", f"结果已保存至：{file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WebSpiderApp(root)
    root.mainloop()