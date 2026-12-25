@echo off
chcp 65001 >nul 2>&1
echo ========================================
echo LsletUI - Nuitka 打包脚本
echo standalone 模式 / 无控制台窗口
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
rem 检查 Nuitka
rem ----------------------------------------
%PYTHON_EXE% -m nuitka --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未安装 Nuitka，请先执行: pip install nuitka ordered-set
    pause
    exit /b 1
)

echo.
echo 生成图标...
%PYTHON_EXE% make_ico.py
if errorlevel 1 (
    if not exist "img\default_icon.ico" (
        echo 错误: 图标生成失败且缺少 img\default_icon.ico
        pause
        exit /b 1
    )
)

echo.
echo 清理旧产物目录...
if exist "..\exe\LsletUI" rmdir /s /q "..\exe\LsletUI"
if exist "..\exe\main.dist" rmdir /s /q "..\exe\main.dist"
if exist "..\exe\main.build" rmdir /s /q "..\exe\main.build"

echo.
echo 开始打包（约 5-15 分钟，请耐心等待）...
echo.

%PYTHON_EXE% -m nuitka ^
    --standalone ^
    --windows-console-mode=disable ^
    --assume-yes-for-downloads ^
    --windows-icon-from-ico=img/default_icon.ico ^
    --enable-plugin=pyside6 ^
    --include-data-dir=img=img ^
    --include-data-files=island_config.json=island_config.json ^
    --include-data-files=capsule_app/liquid_glass.dll=capsule_app/liquid_glass.dll ^
    --output-filename=LsletUI.exe ^
    --output-dir=../exe ^
    --windows-product-version=1.0.2 ^
    --windows-file-description="LsletUI - Lightweight Dynamic Island Application" ^
    --windows-company-name="LsletUI Authors" ^
    --windows-product-name="LsletUI" ^
    main.py

if errorlevel 1 (
    echo.
    echo [错误] LsletUI 打包失败！
    pause
    exit /b 1
)

rem standalone 产物目录名为 main.dist（按入口文件命名），重命名为 LsletUI
if exist "..\exe\main.dist" (
    if exist "..\exe\LsletUI" rmdir /s /q "..\exe\LsletUI"
    move "..\exe\main.dist" "..\exe\LsletUI" >nul
)

echo.
echo ========================================
echo 打包完成！
echo 可执行文件: exe\LsletUI\LsletUI.exe
echo 分发时请打包整个 exe\LsletUI 文件夹
echo ========================================
echo.
pause
