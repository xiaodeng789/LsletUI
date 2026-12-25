# -*- mode: python ; coding: utf-8 -*-
"""
LsletUI 免费功能版 PyInstaller 打包配置
onedir 模式，禁用 UPX，带版本信息
输出目录: ../exe/LsletUI/
"""

import os

from PyInstaller.utils.hooks import collect_submodules

# 基础路径：spec 文件所在目录 (backend/)
BASE_DIR = os.path.dirname(os.path.abspath(SPEC))

datas = [
    # 图标与图片资源
    (os.path.join(BASE_DIR, 'img'), 'img'),
    # 灵动岛外观配置
    (os.path.join(BASE_DIR, 'island_config.json'), '.'),
    # 液态玻璃原生层（与 capsule_app 同级，运行时 ctypes 加载）
    (os.path.join(BASE_DIR, 'capsule_app', 'liquid_glass.dll'), 'capsule_app'),
]

binaries = []

hiddenimports = [
    # PySide6 相关
    'PySide6.QtCore',
    'PySide6.QtGui',
    'PySide6.QtWidgets',
    'PySide6.QtSvg',

    # 系统相关
    'win32api',
    'win32gui',
    'win32con',
    'win32event',
    'win32process',
    'win32com.client',
    'win32com',
    'pythoncom',
    'pywintypes',

    # psutil
    'psutil',
    'psutil._pswindows',

    # 系统通知（win11toast 内部依赖 winrt）
    'win11toast',
    'win10toast',
    'winrt',
    'winrt.runtime',
    'winrt.windows.data.xml.dom',
    'winrt.windows.foundation',
    'winrt.windows.foundation.collections',
    'winrt.windows.globalization',
    'winrt.windows.graphics.imaging',
    'winrt.windows.media.core',
    'winrt.windows.media.ocr',
    'winrt.windows.media.playback',
    'winrt.windows.media.speechsynthesis',
    'winrt.windows.storage',
    'winrt.windows.storage.streams',
    'winrt.windows.ui.notifications',
    'winrt.windows.ui.notifications.management',

    # 音频会话检测（视频应用识别兜底，内部使用 comtypes）
    'pycaw',
    'pycaw.utils',
    'comtypes',

    # GPU 指标（NVML，动态导入，静态分析看不到）
    'pynvml',

    # 标准库（运行时动态导入）
    'json',
    'threading',
    'subprocess',
    'ctypes',
    'ctypes.wintypes',
    'webbrowser',
    'shutil',
    'tempfile',
    'uuid',
    'hashlib',
    'base64',
    'urllib.parse',
]

# 自动收集 capsule_app 全部子模块与 pycaw（运行时才导入，静态分析看不到）
hiddenimports += collect_submodules('capsule_app')
hiddenimports += collect_submodules('pycaw')

a = Analysis(
    ['main.py'],
    pathex=[BASE_DIR],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # 排除不需要的模块，减小体积
        'tkinter',
        '_tkinter',
        'matplotlib',
        'numpy',
        'pandas',
        'scipy',
        'cv2',
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='LsletUI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,  # 禁用 UPX 压缩
    console=False,  # 无控制台窗口
    disable_windowed_traceback=False,
    icon=os.path.join(BASE_DIR, 'img', 'default_icon.ico'),
    version=os.path.join(BASE_DIR, 'version.txt'),  # 版本信息（绝对路径，避免依赖 cwd）
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,  # 禁用 UPX 压缩
    name='LsletUI',
)
