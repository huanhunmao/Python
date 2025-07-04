from plugins.base import BasePlugin

class PluginManager:
    _instance = None
    _plugins = {}

    def __new__(cls):
        if not cls._instance:
            cls._instance = super().__new__(cls)
        return cls._instance

    def register(self, plugin_cls):
        if not issubclass(plugin_cls, BasePlugin):
            raise TypeError("插件必须继承自 BasePlugin")
        self._plugins[plugin_cls.name] = plugin_cls()
        return plugin_cls  # 装饰器必须返回类

    def list_plugins(self):
        return list(self._plugins.keys())

    def get_plugin(self, name):
        return self._plugins.get(name)