# First install: pip install keyboard
import keyboard
import webbrowser
import json
import subprocess
import sys
from pathlib import Path

class SimpleHotkeyLauncher:
    def __init__(self, config_file="hotkeys.json"):
        self.config_file = config_file
        self.hotkeys = {}
        self.load_config()
        
    def load_config(self):
        """Load hotkey configuration"""
        default_config = {
            "hotkeys": [
                {"combo": "ctrl+alt+b", "url": "https://www.bing.com", "description": "Bing"},
                {"combo": "ctrl+alt+y", "url": "https://www.youtube.com", "description": "YouTube"},
                {"combo": "ctrl+alt+c", "url": "https://chat.openai.com", "description": "ChatGPT"},
                {"combo": "ctrl+alt+g", "url": "https://gmail.com", "description": "Gmail"},
                        ]
        }
        
        if Path(self.config_file).exists():
            with open(self.config_file, 'r') as f:
                config = json.load(f)
        else:
            config = default_config
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
        
        for item in config["hotkeys"]:
            if "url" in item:
                self.hotkeys[item["combo"]] = {"type": "url", "url": item["url"], "description": item["description"]}
            elif "action" in item:
                self.hotkeys[item["combo"]] = {"type": "action", "action": item["action"], "description": item["description"]}
    
    def open_url(self, url, description):
        """Open URL and show feedback"""
        print(f"\n✓ Hotkey detected! Opening {description}...")
        webbrowser.open(url)
    
    def start(self):
        """Register and start hotkeys"""
        print("=" * 60)
        print("Hotkey Launcher")
        print("=" * 60)
        print("\nActive Hotkeys:")
        
        # Register each hotkey
        for combo, config in self.hotkeys.items():
            description = config["description"]
            print(f"  {combo:20} → {description}")
            
            if config["type"] == "url":
                keyboard.add_hotkey(combo, self.open_url, args=(config["url"], description))
        
        print("\nPress Ctrl+Shift+Q to quit")
        print("=" * 60)
        
        # Keep the program running until quit hotkey is pressed
        keyboard.wait('ctrl+shift+q')
        print("\nShutting down...")

if __name__ == "__main__":
    launcher = SimpleHotkeyLauncher()
    try:
        launcher.start()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
