import tkinter as tk
from tkinter import filedialog, messagebox
import requests
import re
import csv

class WebSpiderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🕷️ 可视化网页爬虫工具")
        self._build_ui()

    def _build_ui(self):
        # 多行网址输入框
        tk.Label(self.root, text="📥 目标链接（多行）：").grid(row=0, column=0, sticky="w")
        self.url_text = tk.Text(self.root, height=10, width=70)
        self.url_text.grid(row=1, column=0, columnspan=3)

        # 正则输入
        tk.Label(self.root, text="📄 正则提取规则：").grid(row=2, column=0, sticky="w")
        self.regex_entry = tk.Entry(self.root, width=50)
        self.regex_entry.insert(0, r"<title>(.*?)</title>")
        self.regex_entry.grid(row=2, column=1)

        # 预览 & 导出按钮
        tk.Button(self.root, text="预览提取结果", command=self.preview).grid(row=2, column=2)
        tk.Button(self.root, text="导出为CSV", command=self.export_csv).grid(row=3, column=2)

        # 提取结果区域
        self.result_box = tk.Text(self.root, height=10, width=70)
        self.result_box.grid(row=4, column=0, columnspan=3, pady=10)

        self.results = []

    def preview(self):
        self.result_box.delete("1.0", tk.END)
        self.results = []
        urls = self.url_text.get("1.0", tk.END).strip().splitlines()
        pattern = self.regex_entry.get()

        for url in urls:
            try:
                html = requests.get(url, timeout=5).text
                matches = re.findall(pattern, html, re.DOTALL)
                for match in matches:
                    self.results.append((url, match.strip()))
                    self.result_box.insert(tk.END, f"{url} | {match.strip()}\n")
            except Exception as e:
                self.result_box.insert(tk.END, f"{url} | ❌ 错误：{e}\n")

    def export_csv(self):
        if not self.results:
            messagebox.showerror("错误", "没有结果可导出，请先预览")
            return
        filepath = filedialog.asksaveasfilename(defaultextension=".csv",
                                                filetypes=[("CSV文件", "*.csv")])
        if filepath:
            with open(filepath, "w", newline='', encoding="utf-8-sig") as f:
                writer = csv.writer(f)
                writer.writerow(["URL", "提取内容"])
                writer.writerows(self.results)
            messagebox.showinfo("导出完成", f"✅ 已保存到 {filepath}")

# 启动程序
if __name__ == "__main__":
    root = tk.Tk()
    app = WebSpiderApp(root)
    root.mainloop()