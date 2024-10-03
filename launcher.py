import subprocess
import time
import ctypes
import sys

def is_admin():
    """检查当前进程是否以管理员权限运行"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def start_as_admin():
    """重启程序以管理员权限运行"""
    if not is_admin():
        # 重新启动程序，这次使用管理员权限
        ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            sys.executable,
            " ".join(sys.argv),
            None,
            1
        )
        sys.exit()

def launched_games(game_path):
    subprocess.Popen(game_path)
    print("游戏已启动...")

# 示例用法
if __name__ == "__main__":
    start_as_admin()  # 确保以管理员权限运行
    path = [r'D:\Wuthering Waves\Wuthering Waves Game\Client\Binaries\Win64\Client-Win64-Shipping.exe']  # 替换为你的游戏可执行文件路径
    launched_games(path)
    input("按任意键退出...")  # 关闭游戏
