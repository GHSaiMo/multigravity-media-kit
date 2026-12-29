# Video B-Roll & Large Release Packs · 视频空镜与大文件发布包

> 为保持 Git 仓库轻量、支持创作者与 AI Agent 秒级按需取图，所有无字幕无配乐 MP4 实机演示片段、**Blender 3D 工程样机包**与一键下载完整压缩包均托管在本仓库的 **[GitHub Releases](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest)**，**不直接提交进 Git 历史**。

## 1. 纯净视频空镜清单（无字幕 · 无 BGM · 零版本号水印）

| 文件名 | 适用场景 | 语种 | 分辨率 / 时长 |
| :--- | :--- | :--- | :--- |
| `broll-iphone-island-approval-zh.mp4` | 灵动岛展开审批 + 实机流畅交互 | 简体中文 | `1206×2622` · ~26s |
| `broll-iphone-island-approval-en.mp4` | Dynamic Island expanded approval flow | English | `1206×2622` · ~25s |
| `broll-iphone-quota-tokens-zh.mp4` | 5h/7d 额度页、Token 热力图与模型切换 | 简体中文 | `1206×2622` · ~16s |
| `broll-iphone-swarm-plan-diff-zh.mp4` | Swarm 协同、Plan 审批与代码 Diff | 简体中文 | `1206×2622` · ~24s |
| `broll-ipad-split-workspace-zh.mp4` | iPad 双栏大屏分屏工作区演示 | 简体中文 | `1440×1920` · ~27s |

## 2. 完整素材包与 3D 工程源码包（同托管于 Releases）

| 压缩包 | 内容说明 |
| :--- | :--- |
| `Multigravity-Blender-Rigs-v1.4.zip` | 3 套便携 3D 设备工程（Blender 5.x `.blend` 纹理全打包 + 通用 `.glb` 适配 Blender 3.6/4.x / C4D / Spline / Three.js），配合 [`scripts/render_device.py`](../scripts/render_device.py) 一行命令换屏渲染 |
| `Multigravity-Media-Kit-ZH.zip` | 中文全套素材打包（品牌 Logo/图标 + 即发图 + 3D 渲染 + 透明 UI 元件 + 全平台原图 + 速查表） |
| `Multigravity-Media-Kit-EN.zip` | English full creator pack (brand assets + ready-to-post + 3D renders + UI cutouts + raw screenshots + fact sheet) |

## 剪辑与自动化小贴士

- **叠加透明 3D 设备与独立 UI 贴片**：搭配 [`03-blender-renders/transparent/`](../03-blender-renders/transparent/)（3D 设备整机透明 PNG）与 [`07-ui-components/`](../07-ui-components/)（灵动岛审批胶囊、4×4 额度小组件、锁屏实时活动、Apple Watch 审批卡片等精确圆角透明贴片），直接拖入剪映 / CapCut / Premiere / Final Cut / DaVinci Resolve / Remotion 即可做出产品级推拉与画中画动效。
- **让 AI Agent 自动拉取**：直接读取仓库根目录的 [`AGENTS.md`](../AGENTS.md) 与 [`catalog.json`](../catalog.json) 即可获取全部直链与 SHA-256。
- **零门槛自录实机画面**：如需录制自定义对话或更多功能镜头，直接在 App Store / Google Play 下载 Multigravity 并点击首页 **「离线演示模式（Demo Mode）」**，5 秒内无需配对电脑即可录制完整仿真交互。
