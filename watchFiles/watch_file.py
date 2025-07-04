import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from rich import print

class MyHandler(FileSystemEventHandler):
    def on_modified(self, event):
        print(f"📝 文件被修改：{event.src_path}")

    def on_created(self, event):
        print(f"📄 新文件被创建：{event.src_path}")

    def on_deleted(self, event):
        print(f"🗑️ 文件被删除：{event.src_path}")

    def on_moved(self, event):
        print(f"📦 文件被移动：{event.src_path} → {event.dest_path}")

if __name__ == "__main__":
    path = "./watched_folder"  # 监听路径
    observer = Observer()
    observer.schedule(MyHandler(), path=path, recursive=True)
    observer.start()
    print(f"✅ 正在监听：{path}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()