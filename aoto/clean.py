import os, time
from pathlib import Path

def clean_old_files(folder, days=7):
    cutoff = time.time() - days * 86400
    for f in Path(folder).glob("*"):
        print(f"检查文件：{f.name}")
        if f.is_file() and f.stat().st_mtime < cutoff:
            print(f"🗑 删除 {f.name}")
            f.unlink()

clean_old_files("logs", days=7)