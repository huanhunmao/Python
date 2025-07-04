from plugin_manager import PluginManager
from plugins.base import BasePlugin

@PluginManager().register
class ReversePlugin(BasePlugin):
    name = "reverse"

    def run(self, text):
        print(f"[Reverse插件] {text[::-1]}")