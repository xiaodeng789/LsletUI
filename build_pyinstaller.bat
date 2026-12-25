@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo LsletUI - PyInstaller 打包脚本
echo onedir 模式 / 禁用 UPX / 带版本信息
echo ========================================
echo.

cd /d "%~dp0backend"

rem ----------------------------------------
rem 自动检测 Python（优先 py 启动器，其次 PATH 中的 python）
rem ----------------------------------------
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
    echo 错误: 未找到可用的 Python，请先安装 Python 3.9 或更高版本
    pause
    exit /b 1
)
echo 使用 Python: %PYTHON_EXE%
%PYTHON_EXE% --version
echo.

rem ----------------------------------------
rem 检查 PyInstaller
rem ----------------------------------------
echo 检查 PyInstaller...
%PYTHON_EXE% -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo PyInstaller 未安装，正在安装...
    %PYTHON_EXE% -m pip install pyinstaller
    if errorlevel 1 (
        echo PyInstaller 安装失败！
        pause
        exit /b 1
    )
)
%PYTHON_EXE% -m PyInstaller --version
echo.

rem ----------------------------------------
rem 确保 exe 目录存在并清理旧产物
rem ----------------------------------------
if not exist "..\exe" mkdir "..\exe"
echo 清理旧产物目录...
if exist "..\exe\LsletUI" rmdir /s /q "..\exe\LsletUI"
if exist "..\exe\build_LsletUI" rmdir /s /q "..\exe\build_LsletUI"

echo.
echo 开始打包（约 1-3 分钟，请耐心等待）...
echo.

%PYTHON_EXE% -m PyInstaller ^
    --noconfirm ^
    --clean ^
    LsletUI.spec ^
    --distpath="../exe" ^
    --workpath="../exe/build_LsletUI"

if errorlevel 1 (
    echo.
    echo [错误] LsletUI 打包失败！
    pause
    exit /b 1
)

echo.
echo 清理构建临时文件...
if exist "..\exe\build_LsletUI" rmdir /s /q "..\exe\build_LsletUI"

echo.
echo ========================================
echo 打包完成！
echo 可执行文件: exe\LsletUI\LsletUI.exe
echo 分发时请打包整个 exe\LsletUI 文件夹
echo ========================================
echo.
pause
