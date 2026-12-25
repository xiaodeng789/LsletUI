@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo LsletUI - 轻量级灵动岛应用
echo ========================================
echo.

cd /d "%~dp0backend"

rem 自动检测 Python（优先 py 启动器，其次 PATH 中的 python）
set "PYTHON_EXE="
where py >nul 2>&1
if not errorlevel 1 (
    py -3 --version >nul 2>&1
    if not errorlevel 1 set "PYTHON_EXE=py -3"
)
if not defined PYTHON_EXE (
    where python >nul 2>&1
    if not errorlevel 1 (
        python --version >nul 2>&1
        if not errorlevel 1 set "PYTHON_EXE=python"
    )
)
if not defined PYTHON_EXE (
    echo 错误: 未找到可用的 Python，请安装 Python 3.9 或更高版本
    pause
    exit /b 1
)
echo 使用 Python: %PYTHON_EXE%
%PYTHON_EXE% --version
echo.

echo 检查依赖...
%PYTHON_EXE% -c "import PySide6" >nul 2>&1
if errorlevel 1 (
    echo 正在安装依赖...
    %PYTHON_EXE% -m pip install -r requirements.txt
    if errorlevel 1 (
        echo 错误: 依赖安装失败
        pause
        exit /b 1
    )
)

echo.
echo 启动 LsletUI...
%PYTHON_EXE% main.py

if errorlevel 1 (
    echo.
    echo 应用异常退出
    pause
)
