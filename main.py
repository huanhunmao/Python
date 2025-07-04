import importlib
import os
from plugin_manager import PluginManager

def auto_import_plugins():
    for fname in os.listdir("plugins"):
        if fname.endswith(".py") and fname not in ("__init__.py", "base.py"):
            importlib.import_module(f"plugins.{fname[:-3]}")

def main():
    auto_import_plugins()

    pm = PluginManager()
    print("已加载插件：", pm.list_plugins())

    cmd = input("请输入插件名（如 echo/reverse）：")
    text = input("请输入文本：")

    plugin = pm.get_plugin(cmd)
    if plugin:
        plugin.run(text)
    else:
        print("❌ 插件不存在")

if __name__ == "__main__":
    main()