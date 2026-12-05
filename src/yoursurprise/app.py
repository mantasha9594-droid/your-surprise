import asyncio
import toga
from toga.style import Pack
from toga.style.pack import COLUMN

class VirusPrank(toga.App):
    def startup(self):
        main_box = toga.Box(
            style=Pack(
                direction=COLUMN,
                background_color="#000000",
                flex=1,
                align_items="center",
                justify_content="center",
            )
        )

        warning_label = toga.Label(
            "⚠️ SYSTEM OVERRIDE ⚠️\n\nENCRYPTING STORAGE...",
            style=Pack(
                color="#FF0000",
                padding=30,
                text_align="center",
                font_size=18,
                font_weight="bold",
            ),
        )
        main_box.add(warning_label)

        self.main_window = toga.MainWindow(title="System Security")
        self.main_window.content = main_box
        self.main_window.show()

        asyncio.create_task(self.trigger_popups())

    async def trigger_popups(self):
        messages = [
            ("⚠️ SYSTEM ALERT", "Trojan.iOS.Generic detected in system memory."),
            ("🚨 CRITICAL ERROR", "System files are being encrypted... 14%"),
            ("❌ ACCESS DENIED", "Firewall disabled. Uploading files to remote server..."),
            ("💀 FATAL EXCEPTION", "Device override initiated. Do not turn off phone."),
        ]

        await asyncio.sleep(0.5)
        while True:
            for title, msg in messages:
                await self.main_window.dialog(toga.InfoDialog(title, msg))
                await asyncio.sleep(0.1)

def main():
    return VirusPrank(
