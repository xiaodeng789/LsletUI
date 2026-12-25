<p align="center">
  <img src="backend/img/default_icon.png" width="120" alt="LsletUI logo">
</p>

# LsletUI - 轻量级灵动岛应用

Windows 桌面灵动岛应用，屏幕底部常驻胶囊 + 侧边栏面板，使用 Python (PySide6) + Vue 3 实现。

## 功能特性

- **灵动岛胶囊**：屏幕底部常驻，可拖动，鼠标悬停展开详情，无操作自动减淡
- **液态玻璃灵动岛**：C++ + D3D11 渲染 + DXGI 抓屏 + DirectComposition 合成，真实折射玻璃效果；侧边栏控制台同步升级无边框玻璃外观，深色 / 浅色主题支持热切换，关闭玻璃效果即可恢复原有界面样式
- **蓝牙提醒**：耳机连接/断开时弹出通知，侧边栏显示设备电量
- **剪贴板记录**：复制文本/链接/图片时弹出提醒，支持历史面板与链接直达
- **下载进度**：浏览器、迅雷、aria2 等下载任务显示进度与速度，支持全盘目录自动发现
- **硬件告警**：CPU/内存/GPU 过载或高温时提醒，展示负载与网速
- **音乐控制**：基于 Windows SMTC 显示正在播放，支持上一曲/播放暂停/下一曲
- **通话提醒**：Teams/微信/QQ 语音通话时显示计时胶囊；支持 qq.exe / qqex.exe，动态轮询策略兼顾响应与防误触发，3 秒挂断冷却避免状态频繁跳动
- **验证码一键复制**：监听系统通知，智能识别短信、邮件验证码并自动去重；识别后灵动岛弹出胶囊提示，点击一键复制。验证码不会保存到本地，明文不写入日志，保护隐私
- **跨设备互传**：局域网文件传输与剪贴板双向同步，手机扫码快速上传、下载文件；支持网卡手动选择、网络状态自检、防火墙一键放行，连接请求状态直观可见，三步自检快速定位网络问题
- **游戏帧率悬浮显示**：内置帧率采集模块，检测到全屏游戏（窗口占屏≥90%）时灵动岛自动展开，实时展示 FPS、CPU 占用、GPU 温度与内存占用；侧边栏和灵动岛共用采集服务，只需一次 UAC 授权
- **游戏识别能力增强**：优化多条件识别判定逻辑，新增窗口类名黑白名单、游戏路径白名单、进程前缀匹配、GPU 3D 负载兜底识别；island\_config.json 内游戏黑名单/白名单配置支持热加载，修改后无需重启
- **日志控制台**：设置页改版为深色等宽日志视图，支持日志过滤、暂停滚动、自动滚动、复制、清空；运行输出缓存于内存环形缓冲区，方便快速排查运行异常
- **侧边栏**：蓝牙设备、正在播放、待办事项、文件中转、快捷链接、关于
- **高级设置**：开机自启动、自动减淡、界面语言（中文/English）、各类提醒开关、数据管理
- **Steam 云备份**：纯 C 原生 DLL 接入 Steamworks 云存储，备份设置、剪贴板历史与书架元数据；未安装 Steam 或未配置 AppID 时自动降级为本地快照
- **单实例守护**：全局互斥锁防止重复启动

## 快速开始

### 环境要求

- Windows 10/11
- Python 3.9+（建议 3.1
- Node.js 18+（仅构建侧边栏前端时需要）

### 启动灵动岛

```bash
cd pyisland-lite
start.bat
```

`start.bat` 会自动检查 Python 环境并安装依赖（PySide6 等），然后启动主程序 `backend/main.py`。

也可以手动启动：

```bash
cd backend
pip install -r requirements.txt
python main.py
```

### 构建前端（可选）

仓库已附带构建好的 `frontend/dist`，修改前端源码后需重新构建：

```bash
cd frontend
npm install
npm run build
```

### 停止灵动岛

命令行启动时按 `Ctrl+C` 停止，或在任务管理器中结束对应 python 进程。

## 配置说明

设置通过侧边栏「高级设置」界面修改，持久化于 `~/.pyisland_lite/settings.json`：

```json
{
  "autostart": false,
  "auto_dim": true,
  "auto_dim_delay": 10000,
  "notify_bluetooth": true,
  "notify_clipboard": true,
  "notify_download": true,
  "notify_hardware": true,
  "notify_call": true,
  "language": "zh"
}
```

| 配置项               | 说明                             | 默认值   |
| ----------------- | ------------------------------ | ----- |
| autostart         | 开机自启动（写入注册表 Run 键）             | false |
| auto\_dim         | 胶囊无操作自动减淡                      | true  |
| auto\_dim\_delay  | 自动减淡延迟(ms)，可选 5000/10000/30000 | 10000 |
| notify\_bluetooth | 蓝牙连接提醒                         | true  |
| notify\_clipboard | 剪贴板记录提醒                        | true  |
| notify\_download  | 下载进度提醒                         | true  |
| notify\_hardware  | 硬件高负载告警                        | true  |
| notify\_call      | 通话状态提醒                         | true  |
| language          | 界面语言，zh（中文）/ en（English）       | zh    |

## 操作说明

1. **拖动**：按住胶囊拖动调整位置
2. **悬停**：鼠标悬停展开胶囊详情（歌曲/下载/设备等信息）
3. **单击**：打开/关闭侧边栏面板
4. **通知胶囊**：蓝牙、剪贴板、下载等事件自动弹出，稍后自动收回
5. **剪贴板历史**：复制通知展示期间点击胶囊打开历史面板，点行回贴、Esc 关闭

## 项目结构

```
pyisland-lite/
├── backend/
│   ├── main.py                          # 程序入口
│   ├── resource_path.py                 # 资源路径兼容（开发/打包）
│   ├── capsule_app/                     # 核心功能模块
│   │   ├── capsule_window.py            # 灵动岛胶囊窗口
│   │   ├── side_panel_window.py         # 侧边栏窗口（内嵌 Web 前端）
│   │   ├── settings_backend.py          # 设置持久化与应用
│   │   ├── smtc_monitor_backend.py      # 音乐状态监控（Windows SMTC）
│   │   ├── bluetooth_backend.py         # 蓝牙设备与连接通知
│   │   ├── download_monitor_backend.py  # 下载进度监控
│   │   ├── clipboard_backend.py         # 剪贴板监听
│   │   ├── clipboard_panel_window.py    # 剪贴板历史面板
│   │   ├── hardware_monitor_backend.py  # 硬件监控告警
│   │   └── call_monitor_backend.py      # 通话状态检测
│   └── img/                             # 图标与图片资源
├── native/steam_cloud/                  # Steam 云备份纯 C 适配层（CMake 构建）
├── frontend/                            # 侧边栏 Web 前端
│   ├── src/features/                    # 各功能面板组件（Vue）
│   └── dist/                            # 构建产物（npm run build 生成）
├── start.bat                            # 一键启动（检查环境并安装依赖）
├── build_nuitka.bat                     # Nuitka 打包脚本（输出到 exe/）
└── README.md
```

## 技术栈

- Python 3.9+ / PySide6（Qt6，胶囊与侧边栏窗口）
- Vue 3 + Vite（侧边栏界面，经 Qt WebEngine 加载）
- psutil / pywin32 / pycaw（硬件、WMI、通话检测）
- win11toast（系统通知）
- 纯 C11 + Steamworks flat API（Steam 云备份原生适配层）
- Nuitka（可选，打包为独立 exe）
