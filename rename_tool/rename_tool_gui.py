import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class RenameTool:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Python 文件批量重命名工具")
        self.folder_path = tk.StringVar()
        self.prefix = tk.StringVar()
        self.suffix = tk.StringVar()
        self.find_text = tk.StringVar()
        self.replace_text = tk.StringVar()
        self.extension_filter = tk.StringVar()

        self._build_ui()

    def _build_ui(self):
        # 文件夹选择
        tk.Label(self.root, text="📁 文件夹路径:").grid(row=0, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.folder_path, width=50).grid(row=0, column=1)
        tk.Button(self.root, text="浏览", command=self.browse_folder).grid(row=0, column=2)

        # 输入框行
        tk.Label(self.root, text="🔤 前缀:").grid(row=1, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.prefix).grid(row=1, column=1, sticky="w")

        tk.Label(self.root, text="后缀:").grid(row=2, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.suffix).grid(row=2, column=1, sticky="w")

        tk.Label(self.root, text="🔁 查找:").grid(row=3, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.find_text).grid(row=3, column=1, sticky="w")

        tk.Label(self.root, text="替换为:").grid(row=4, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.replace_text).grid(row=4, column=1, sticky="w")

        tk.Label(self.root, text="📂 文件类型过滤（如 .jpg）:").grid(row=5, column=0, sticky="w")
        tk.Entry(self.root, textvariable=self.extension_filter).grid(row=5, column=1, sticky="w")

        # 按钮行
        tk.Button(self.root, text="预览", command=self.preview).grid(row=6, column=1, sticky="e")
        tk.Button(self.root, text="执行重命名", command=self.rename_files).grid(row=6, column=2)

        # 预览区域
        self.preview_box = tk.Text(self.root, height=10, width=80)
        self.preview_box.grid(row=7, column=0, columnspan=3, pady=10)

    def browse_folder(self):
        folder = filedialog.askdirectory()
        self.folder_path.set(folder)

    def generate_new_name(self, name):
        name_wo_ext, ext = os.path.splitext(name)
        if self.find_text.get():
            name_wo_ext = re.sub(self.find_text.get(), self.replace_text.get(), name_wo_ext)
        new_name = f"{self.prefix.get()}{name_wo_ext}{self.suffix.get()}{ext}"
        return new_name

    def preview(self):
        self.preview_box.delete("1.0", tk.END)
        folder = self.folder_path.get()
        if not os.path.isdir(folder):
            messagebox.showerror("错误", "请选择一个有效文件夹")
            return
        ext_filter = self.extension_filter.get()
        files = os.listdir(folder)
        for file in files:
            if not os.path.isfile(os.path.join(folder, file)):
                continue
            if ext_filter and not file.lower().endswith(ext_filter):
                continue
            new_name = self.generate_new_name(file)
            self.preview_box.insert(tk.END, f"{file} → {new_name}\n")

    def rename_files(self):
        folder = self.folder_path.get()
        if not os.path.isdir(folder):
            messagebox.showerror("错误", "请选择一个有效文件夹")
            return
        ext_filter = self.extension_filter.get()
        files = os.listdir(folder)
        count = 0
        for file in files:
            if not os.path.isfile(os.path.join(folder, file)):
                continue
            if ext_filter and not file.lower().endswith(ext_filter):
                continue
            old_path = os.path.join(folder, file)
            new_name = self.generate_new_name(file)
            new_path = os.path.join(folder, new_name)
            if old_path != new_path:
                os.rename(old_path, new_path)
                count += 1
        messagebox.showinfo("重命名完成", f"✅ 共重命名了 {count} 个文件")

# 运行应用
if __name__ == "__main__":
    root = tk.Tk()
    app = RenameTool(root)
    root.mainloop()