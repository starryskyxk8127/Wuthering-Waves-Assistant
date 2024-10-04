import pyautogui

# 屏幕分辨率检查
def screen_size():
    width, height = pyautogui.size()
    if width == 1920 and height == 1080:
        return True
    else:
        print("屏幕分辨率不正确，请调整分辨率至 1920x1080 并重启软件。")
        return False

if __name__ == '__main__':

    print(screen_size())
