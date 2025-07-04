from plugin_manager import PluginManager
from plugins.base import BasePlugin

@PluginManager().register
class EchoPlugin(BasePlugin):
    name = "echo"

    def run(self, text):
        print(f"[Echo插件] {text}")