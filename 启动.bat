@echo off
pushd "%~dp0"
set SCRIPT_NAME="D:\items\Wuthering-Waves-Assistant\Wuthering-Waves-Assistant\main.py"
set PYTHON_PATH=""C:\Users\starr\AppData\Local\Programs\Python\Python38\python.exe""

rem 检查是否以管理员身份运行
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo 请求以管理员身份运行...
    powershell -Command "Start-Process cmd -ArgumentList '/c %~s0' -Verb RunAs"
    exit /b
)

rem 以管理员身份运行Python脚本
%PYTHON_PATH% %SCRIPT_NAME%
