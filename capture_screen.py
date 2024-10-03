import pyautogui
import os
from datetime import datetime
def capture_screen(folder_path = "None"):
    """
    捕获并保存屏幕截图。

    使用Pyautogui库来捕获当前屏幕，并将截图保存到指定文件夹中（可选）

    返回:
    返回捕获的截图对象。
    """
    # 捕获屏幕截图
    screenshot = pyautogui.screenshot()

    if folder_path != "None" :
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        # 确保截图文件夹存在
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        # 保存截图
        screenshot.save(f"{folder_path}/screenshot_{timestamp}.png")

    return screenshot

if __name__ == "__main__":
    capture_screen(folder_path = "cache/screenshots")
