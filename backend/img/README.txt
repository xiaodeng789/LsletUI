LsletUI 图标与图片资源说明

应用图标
- default_icon.svg      默认图标矢量源文件
- default_icon.png      256x256 PNG（README 展示用）
- default_icon.ico      Windows 图标（由 make_ico.py 生成，供窗口/打包使用）

如需更换应用图标：先修改 default_icon.svg，再在 backend 目录运行：
    python make_ico.py
重新生成 default_icon.ico。

界面与灵动岛图标（SVG）
- 界面.svg、代码.svg、设置.svg、提醒.svg、链接.svg：主界面导航图标
- 剪贴板.svg、复制.svg：剪贴板历史面板
- 上一个.svg、播放.svg、暂停.svg、下一个.svg：音乐控制按钮

其他
- bluetooth-BtTQvFRP.png：蓝牙页导航图标
- music logo/：关于页「支持的音乐平台」图标
- yingjian/：关于页「支持的硬件平台」图标
