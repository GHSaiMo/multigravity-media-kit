# Multigravity 官方创作者素材库（Media & Press Kit）

<p align="center">
  <img src="01-brand/logo-color-1024.png" alt="Multigravity Logo" width="120" />
</p>

<p align="center">
  <b>简体中文</b> &nbsp;|&nbsp; <a href="README_EN.md">English</a> &nbsp;|&nbsp; <a href="AGENTS.md">🤖 AGENTS.md</a> &nbsp;|&nbsp; <a href="catalog.json">📦 catalog.json</a>
</p>

<p align="center">
  <a href="https://multigravity.app/">官方网站</a> &nbsp;·&nbsp;
  <a href="https://github.com/GHSaiMo/antigravity-mobile">主代码仓库</a> &nbsp;·&nbsp;
  <a href="https://apps.apple.com/app/id6835508934">App Store</a> &nbsp;·&nbsp;
  <a href="https://play.google.com/store/apps/details?id=com.ghsaimo.multigravity">Google Play</a> &nbsp;·&nbsp;
  <a href="https://github.com/GHSaiMo/multigravity-media-kit/releases/latest"><b>一键下载完整压缩包 · 3D 工程 · 视频 B-Roll</b></a>
</p>

本仓库面向 **视频 UP 主、X (Twitter) / 小红书 / 即刻博主、技术媒体、社区分享者及创作者的 AI Agent**，集中提供 **Multigravity（Google Antigravity 开源原生移动伴侣）** 的中英双语高清实机渲染图、**无白边纯透明底 Alpha 3D 元件**、**独立 UI 原子透明贴片**、可自定义换屏的 **Blender `.blend` / 通用 `.glb` 3D 工程源码**、纯净无框原图、无字幕视频空镜与事实速查表。

> **免逐一申请授权声明**：本仓库及 Releases 内所有素材均**免费开放**用于商业或非商业视频（含开启平台流量的评测/教程/口播）、图文分享、PPT 与二次剪辑，无需私信审批。仅请保持 Logo 原始比例、不冒充官方账号、不将本地网关误标为“账号反代/破解工具”。3D 设备样机及第三方商标声明详见 [LICENSE.md](LICENSE.md)。

---

## 🤖 发给你的 AI Agent 直接调用（Agent-Native）

如果你使用 **Claude Code、Codex、Antigravity、Cursor 或 Remotion / 视频剪辑 Agent** 制作内容，直接把下面这句话发给它——无需全量克隆，Agent 会自动读 [`AGENTS.md`](AGENTS.md) 与 [`catalog.json`](catalog.json) 按需直取透明图、UI 贴片或跑 Blender 自定义换屏渲染：

```text
请先阅读 https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/AGENTS.md 和 https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/catalog.json ，按需直取 Multigravity 官方透明 3D 设备图、独立 UI 贴片或事实速查表，帮我制作本期视频/封面/图文素材（严格遵循零洋红规范与 @MultigravityApp 官方口径）。
```

> 机器可读索引：[`AGENTS.md`](AGENTS.md)（双语 Agent 操作手册） · [`llms.txt`](llms.txt)（AI 发现清单） · [`catalog.json`](catalog.json)（全库文件尺寸 / SHA-256 / Alpha 校验 / Raw 直链） · [`06-creator-brief/blender-rigs-manifest.json`](06-creator-brief/blender-rigs-manifest.json)（3D 工程槽位清单）。

---

## ⚡ 30 秒按需取图指南

| 你的创作场景 | 推荐直达目录 / 入口 | 拿来就能干嘛 |
| :--- | :--- | :--- |
| **发 X / 小红书 / 即刻图文** | [`02-ready-to-post/zh/`](02-ready-to-post/zh/) · [`en/`](02-ready-to-post/en/) | 5 张 16:9 高清无死字精选图，挑 4 张直接凑 X 四图联排 |
| **剪 B 站 / YouTube / Remotion 视频** | [`03-blender-renders/transparent/zh/`](03-blender-renders/transparent/zh/) + [`07-ui-components/zh/`](07-ui-components/zh/) | **紧裁 32px 留白、零光晕污点的透明 3D 设备 PNG** + **灵动岛/小组件/锁屏/手表独立圆角 UI 贴片**，直接拖进剪映/PR/达芬奇/Remotion 做弹簧飞入 |
| **做浅色封面 / PPT / 公众号排版** | [`03-blender-renders/studio-light/zh/`](03-blender-renders/studio-light/zh/) | Apple 瓷白棚拍（零泛白雾感）+ `v1.4.0` 原生浅色模式 UI |
| **换自己的截图 / 自定义 3D 镜头角度** | [Releases `Multigravity-Blender-Rigs-v1.4.zip`](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest) + [`scripts/render_device.py`](scripts/render_device.py) | 3 套便携 3D 硬件工程（Blender 5.x `.blend` 纹理全打包 + 通用 `.glb` 适配 Blender 3.6/4.x / C4D / Spline / Three.js），一行 CLI 自动换屏渲染 |
| **套自己的设备壳 / 局部放大特写** | [`04-raw-screenshots/zh/`](04-raw-screenshots/zh/) · [`en/`](04-raw-screenshots/en/) | 覆盖 iPhone（深/浅）、iPad、iPhone Duo 折叠屏、Apple Watch、Android 全平台纯净无框 PNG |
| **写口播稿 / 核对参数与外链** | [`06-creator-brief/fact-sheet-zh.md`](06-creator-brief/fact-sheet-zh.md) · [`links-and-handles.md`](06-creator-brief/links-and-handles.md) | 15/35/60 字定位、v1.4.0 核心亮点、安全口径与一键安装命令 |
| **懒得逐张下？打包带走** | **[GitHub Releases 完整包下载](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest)** | 提供 `Multigravity-Media-Kit-ZH.zip`、`EN.zip`、`Blender-Rigs-v1.4.zip` 与 5 条无字无 BGM 空镜 MP4 |

---

## 🎨 一、精选即发套装（Ready-to-Post · X 四图联排直出）

无硬编码大字、无过期版本号水印，可直接单发或任选 4 张发 X 信息流（中文版在 [`02-ready-to-post/zh/`](02-ready-to-post/zh/)，英文版在 [`02-ready-to-post/en/`](02-ready-to-post/en/)）：

<table>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/01-lineup-4devices.jpg"><img src="02-ready-to-post/zh/01-lineup-4devices.jpg" alt="Multigravity 四端全家福 3D 渲染" /></a><br/>
      <b>01 · 全端协同全家福（MacBook + iPad + iPhone + Watch）</b><br/>
      <sub><a href="02-ready-to-post/zh/01-lineup-4devices.jpg">中文高清 JPG</a> · <a href="02-ready-to-post/en/01-lineup-4devices.jpg">English JPG</a> · <a href="03-blender-renders/studio-dark/zh/lineup-4devices-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/02-dynamic-island-approval.jpg"><img src="02-ready-to-post/zh/02-dynamic-island-approval.jpg" alt="iPhone 灵动岛展开审批与主屏小组件" /></a><br/>
      <b>02 · 灵动岛一键审批 + 桌面 5h/7d 小组件</b><br/>
      <sub><a href="02-ready-to-post/zh/02-dynamic-island-approval.jpg">中文高清 JPG</a> · <a href="02-ready-to-post/en/02-dynamic-island-approval.jpg">English JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-island-dark.png">无损 PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/03-apple-watch-approval.jpg"><img src="02-ready-to-post/zh/03-apple-watch-approval.jpg" alt="Apple Watch 抬腕命令审批 3D 渲染" /></a><br/>
      <b>03 · Apple Watch 抬腕终端命令审批（左侧留白便加标题）</b><br/>
      <sub><a href="02-ready-to-post/zh/03-apple-watch-approval.jpg">中文高清 JPG</a> · <a href="02-ready-to-post/en/03-apple-watch-approval.jpg">English JPG</a> · <a href="03-blender-renders/studio-dark/zh/watch-approval-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg"><img src="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg" alt="浅色极简棚拍 iPad 与 iPhone 实机渲染" /></a><br/>
      <b>04 · 浅色瓷白棚拍 · iPad + iPhone 原生浅色模式</b><br/>
      <sub><a href="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg">中文高清 JPG</a> · <a href="02-ready-to-post/en/04-light-mode-ipad-iphone.jpg">English JPG</a> · <a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png">无损 PNG</a></sub>
    </td>
  </tr>
</table>

> 另附第 5 张备选卡片：**5h / 每周额度与重置保险库 3D 特写**（[中文 JPG](02-ready-to-post/zh/05-quota-reset-vault.jpg) · [English JPG](02-ready-to-post/en/05-quota-reset-vault.jpg) · [无损 PNG](03-blender-renders/studio-dark/zh/iphone-quota-dark.png)）。

---

## 🧩 二、独立 UI 原子透明贴片（`07-ui-components/` · 视频动效 & 封面神装）

专供 **剪映 / Premiere / DaVinci / Remotion / 封面排版** 直接做悬浮弹出、画中画与弹簧动效的 **精确 Apple 连续圆角透明 PNG**（全部通过 `scripts/verify-assets.py` 像素级门禁：`dirtyZeroAlpha = 0`、四角纯透明、零背景残边）：

<table>
  <tr>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/dynamic-island-approval.png"><img src="07-ui-components/zh/dynamic-island-approval.png" alt="灵动岛展开审批透明贴片" /></a><br/>
      <b>灵动岛展开审批胶囊</b><br/>
      <sub><code>1122×480</code> · <a href="07-ui-components/zh/dynamic-island-approval.png">中文 PNG</a> · <a href="07-ui-components/en/dynamic-island-approval.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/lockscreen-live-activity.png"><img src="07-ui-components/zh/lockscreen-live-activity.png" alt="锁屏 Live Activity 审批卡片透明贴片" /></a><br/>
      <b>锁屏 Live Activity 交互卡片</b><br/>
      <sub><code>1122×332</code> · <a href="07-ui-components/zh/lockscreen-live-activity.png">中文 PNG</a> · <a href="07-ui-components/en/lockscreen-live-activity.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/home-widget-4x4.png"><img src="07-ui-components/zh/home-widget-4x4.png" alt="iOS 4x4 额度小组件透明贴片" width="220" /></a><br/>
      <b>4×4 实时额度与会话小组件</b><br/>
      <sub><code>1049×1095</code> · <a href="07-ui-components/zh/home-widget-4x4.png">中文 PNG</a> · <a href="07-ui-components/en/home-widget-4x4.png">EN PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/quota-reset-vault.png"><img src="07-ui-components/zh/quota-reset-vault.png" alt="额度重置保险库卡片透明贴片" width="200" /></a><br/>
      <b>5h/7d 额度与重置保险库</b><br/>
      <sub><code>1114×1319</code> · <a href="07-ui-components/zh/quota-reset-vault.png">中文 PNG</a> · <a href="07-ui-components/en/quota-reset-vault.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/watch-approval-card.png"><img src="07-ui-components/zh/watch-approval-card.png" alt="Apple Watch 审批圆角界面透明贴片" width="170" /></a><br/>
      <b>Apple Watch 抬腕审批卡片</b><br/>
      <sub><code>416×496</code> · <a href="07-ui-components/zh/watch-approval-card.png">中文 PNG</a> · <a href="07-ui-components/en/watch-approval-card.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/watch-complications.png"><img src="07-ui-components/zh/watch-complications.png" alt="Apple Watch 表盘复杂功能透明贴片" width="170" /></a><br/>
      <b>Apple Watch 表盘复杂功能</b><br/>
      <sub><code>416×496</code> · <a href="07-ui-components/zh/watch-complications.png">中文 PNG</a> · <a href="07-ui-components/en/watch-complications.png">EN PNG</a></sub>
    </td>
  </tr>
</table>

---

## 🧊 三、Blender 3D 实机渲染库（3 种风格 · 全程零文字遮挡）

全部使用 Blender Cycles 光线追踪实机渲染，按背景风格分为 3 套，**零水印、零死版本号**：

### 1. 透明底 Alpha 元件（紧裁 32px 安全边距 · 零光晕污点）
纯 8-bit RGBA 透明通道 PNG，自动紧裁多余画布并四边保留 `32px` 透明安全边距（完整表带不裁边、`dirtyZeroAlpha = 0`），可直接拖入 **剪映 / CapCut / Premiere / Final Cut / DaVinci Resolve / Remotion / Figma / Canva** 自由换底色与缩放飞入：

<table>
  <tr>
    <td align="center" width="33%">
      <a href="03-blender-renders/transparent/zh/lineup-4devices-alpha.png"><img src="03-blender-renders/transparent/zh/lineup-4devices-alpha.png" alt="四端全家福透明底 PNG" /></a><br/>
      <b>四端全家福（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/lineup-4devices-alpha.png">中文 PNG</a> · <a href="03-blender-renders/transparent/en/lineup-4devices-alpha.png">English PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="03-blender-renders/transparent/zh/iphone-island-alpha.png"><img src="03-blender-renders/transparent/zh/iphone-island-alpha.png" alt="iPhone 灵动岛审批透明底 PNG" height="220" /></a><br/>
      <b>iPhone 灵动岛审批（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/iphone-island-alpha.png">中文 PNG</a> · <a href="03-blender-renders/transparent/en/iphone-island-alpha.png">English PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="03-blender-renders/transparent/zh/watch-approval-alpha.png"><img src="03-blender-renders/transparent/zh/watch-approval-alpha.png" alt="Apple Watch 命令审批透明底 PNG" height="220" /></a><br/>
      <b>Apple Watch 完整表带审批（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/watch-approval-alpha.png">中文 PNG</a> · <a href="03-blender-renders/transparent/en/watch-approval-alpha.png">English PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%" colspan="2">
      <a href="03-blender-renders/transparent/zh/iphone-home-light-alpha.png"><img src="03-blender-renders/transparent/zh/iphone-home-light-alpha.png" alt="iPhone 浅色模式透明底 PNG" height="220" /></a><br/>
      <b>iPhone 浅色模式（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/iphone-home-light-alpha.png">中文 PNG</a> · <a href="03-blender-renders/transparent/en/iphone-home-light-alpha.png">English PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="03-blender-renders/transparent/zh/ipad-plan-light-alpha.png"><img src="03-blender-renders/transparent/zh/ipad-plan-light-alpha.png" alt="iPad 浅色计划审批透明底 PNG" height="220" /></a><br/>
      <b>iPad 浅色 Plan 审批（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/ipad-plan-light-alpha.png">中文 PNG</a> · <a href="03-blender-renders/transparent/en/ipad-plan-light-alpha.png">English PNG</a></sub>
    </td>
  </tr>
</table>

### 2. 浅灰瓷白棚拍（Studio Light · `1920×1080` 无损 PNG）
<table>
  <tr>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png"><img src="03-blender-renders/studio-light/zh/ipad-iphone-light.png" alt="浅灰棚拍 iPad + iPhone" /></a><br/>
      <b>iPad + iPhone 双机浅色棚拍</b><br/>
      <sub><a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png">中文 PNG</a> · <a href="03-blender-renders/studio-light/en/ipad-iphone-light.png">English PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-light/zh/iphone-home-light.png"><img src="03-blender-renders/studio-light/zh/iphone-home-light.png" alt="浅灰棚拍 iPhone 单机" /></a><br/>
      <b>iPhone 单机浅色棚拍</b><br/>
      <sub><a href="03-blender-renders/studio-light/zh/iphone-home-light.png">中文 PNG</a> · <a href="03-blender-renders/studio-light/en/iphone-home-light.png">English PNG</a></sub>
    </td>
  </tr>
</table>

### 3. 暗调钛金棚拍（Studio Dark · `1920×1080` Keynote 极客质感）
完整 4 张 1080p 无损 PNG 位于 [`03-blender-renders/studio-dark/zh/`](03-blender-renders/studio-dark/zh/) 与 [`03-blender-renders/studio-dark/en/`](03-blender-renders/studio-dark/en/)：
- `lineup-4devices-dark.png`（四端全家福）
- `iphone-island-dark.png`（灵动岛审批 + 主屏小组件）
- `iphone-quota-dark.png`（5h/7d 实时配额 + 额度重置保险库）
- `watch-approval-dark.png`（Apple Watch 46mm 抬腕审批特写）

---

## 🛠️ 四、开源 3D 工程源码（`.blend` + 通用 `.glb` + 一键换屏 CLI）

想要**把你自己的截图换上 3D 手机/平板/手表**，或自由调整机位、做 3D 运镜？我们已将全套便携 3D 工程打包至 **[GitHub Releases `Multigravity-Blender-Rigs-v1.4.zip`](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest)**（`13.1 MiB`，双格式零断链），并配套跨平台自动化脚本 [`scripts/render_device.py`](scripts/render_device.py)：

| 工程包内模型 | `.blend`（Blender 5.x 纹理全打包） | `.glb`（通用 glTF 2.0） | 标准屏幕材质槽位与比例 |
| :--- | :--- | :--- | :--- |
| **四端全家福** | `blend/multigravity-lineup-4devices.blend` | `glb/multigravity-lineup-4devices.glb` | `MGY_Screen_MacBook` (`2840×1620`) · `MGY_Screen_iPad` (`2064×2752`) · `MGY_Screen_iPhone` (`1206×2622`) · `MGY_Screen_Watch` (`416×496`) |
| **iPhone 单机** | `blend/multigravity-iphone-hero.blend` | `glb/multigravity-iphone-hero.glb` | `MGY_Screen_iPhone` (`1206×2622`) |
| **Apple Watch 46mm** | `blend/multigravity-watch-hero.blend` | `glb/multigravity-watch-hero.glb` | `MGY_Screen_Watch` (`416×496`)，双机位（居中完整表带 / 右偏 Keynote 留白） |

- **软件兼容性**：**Blender 5.x** 直接使用 `blend/*.blend`（含完整 Cycles 棚拍材质与灯光、默认关闭 Glare 防透明污点）；**Blender 3.6 / 4.x、Cinema 4D、Spline、Three.js、Keynote** 请使用 `glb/*.glb`。
- **一行命令自动换屏渲染**（自动识别 `OPTIX → CUDA → METAL → HIP → CPU`，透明模式自动清零 `alpha=0` 脏像素并紧裁留白）：

```bash
blender -b --python scripts/render_device.py -- \
  --input /path/to/blend/multigravity-iphone-hero.blend \
  --screen /path/to/my-screenshot.png \
  --style alpha --tight-crop --pad 32 \
  --out my-iphone-3d-alpha.png
```

> 完整参数说明与机器可读槽位表见 [`AGENTS.md`](AGENTS.md) 与 [`06-creator-brief/blender-rigs-manifest.json`](06-creator-brief/blender-rigs-manifest.json)。所有 3D 样机均为程序化通用硬件外观模型，详见 [LICENSE.md](LICENSE.md)。

---

## 📱 五、全平台纯净无框原图（Raw Screenshots）

适合自己套样机壳、做局部放大高亮或长文分步图解，完整目录见 [`04-raw-screenshots/zh/`](04-raw-screenshots/zh/) 与 [`04-raw-screenshots/en/`](04-raw-screenshots/en/)：

- **iPhone 深色模式**（12 张）：首页、灵动岛展开审批、锁屏 Live Activity、桌面 4×4 小组件、5h/7d 额度与保险库、20 周 Token 热力图、高危命令审批、Swarm 蜂巢、Mermaid Plan 审批、Diff 代码变更、全双工语音、分享长图卡片
- **iPhone 浅色模式**（3 张）：首页、Mermaid 计划、合并报告
- **iPad**（3 张）：深色 Plan、浅色 Plan、浅色报告
- **iPhone Duo 折叠屏**（2 张）：双栏并发子代理工作流（深色 / 浅色）
- **Apple Watch**（6 张）：会话列表、标准/高危审批、语音快捷回复、额度监控、表盘复杂功能
- **Android**（4 张）：深色/浅色首页、命令审批、原生推送通知

---

## 🏷️ 六、品牌基础资产（Logo、App Icon 与色板）

<table>
  <tr>
    <td align="center" width="25%">
      <a href="01-brand/logo-color.svg"><img src="01-brand/logo-color-1024.png" width="110" alt="Multigravity 彩色 Logo" /></a><br/>
      <b>彩色主 Logo</b><br/>
      <sub><a href="01-brand/logo-color.svg">SVG 矢量</a> · <a href="01-brand/logo-color-1024.png">透明 PNG</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="01-brand/app-icon-rounded-1024.png"><img src="01-brand/app-icon-rounded-1024.png" width="90" alt="App Icon 圆角版" /></a><br/>
      <b>App Icon（1024px）</b><br/>
      <sub><a href="01-brand/app-icon-rounded-1024.png">连续圆角透明 PNG</a> · <a href="01-brand/app-icon-1024.png">满幅方形 PNG</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="01-brand/logo-mono-dark.svg"><img src="01-brand/logo-mono-dark-1024.png" width="110" alt="深色单色 Logo" /></a><br/>
      <b>单色 Logo（浅底用）</b><br/>
      <sub><a href="01-brand/logo-mono-dark.svg">SVG 矢量</a> · <a href="01-brand/logo-mono-dark-1024.png">透明 PNG</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="01-brand/logo-mono-light.svg"><img src="01-brand/avatar-circle-1024.png" width="90" alt="圆形透明头像与浅色单色 Logo" /></a><br/>
      <b>白字单色 & 圆形头像</b><br/>
      <sub><a href="01-brand/logo-mono-light.svg">纯白 SVG</a> · <a href="01-brand/logo-mono-light-1024.png">纯白 PNG</a> · <a href="01-brand/avatar-circle-1024.png">透明圆形头像</a></sub>
    </td>
  </tr>
</table>

> 标准色板 Hex（Apple HIG + 零洋红规范）请见 [`01-brand/brand-colors.md`](01-brand/brand-colors.md)。

---

## 🎬 七、无字幕视频空镜（Video B-Roll）与一键打包下载

为保持本仓库轻量、秒级克隆，MP4 视频空镜、Blender 3D 工程源码与完整压缩包托管在 **[GitHub Releases](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest)**：

- `Multigravity-Media-Kit-ZH.zip` / `Multigravity-Media-Kit-EN.zip`：对应语种全套品牌文件 + 精选即发图 + Blender 深/浅/透明 3D 渲染 + 独立 UI 透明贴片 + 全平台原图 + 文案速查表；
- `Multigravity-Blender-Rigs-v1.4.zip`：3 套便携 `.blend` + `.glb` 3D 硬件工程包；
- **干净视频 B-Roll**：含 iPhone 灵动岛审批、配额切换、Swarm 协同、iPad 分屏等无字幕、无 BGM、零水印实机录屏，详细列表见 [`05-video-broll/README.md`](05-video-broll/README.md)。

---

## 📋 八、创作者速查口径（防说错）

- **一句话介绍**：Multigravity 是 Google Antigravity 的开源原生移动伴侣（MIT 协议，非 Google 官方），支持 iOS / iPadOS / watchOS / Android / Web。
- **架构与安全**：宿主机本地运行轻量 Go 网关（`mgy`），手机经局域网、Tailscale、IPv6 或零知识端到端加密（E2EE）中继直连你自己的工作区，**手机端不存 Google 密码**。
- **最简安装**：`brew install GHSaiMo/tap/mgy` → 运行 `mgy` → App Store / Google Play 搜索 **Multigravity** 扫码即连（未连电脑也可点首页 **离线 Demo Mode** 5 秒体验与录屏）。
- **更多卖点与全部官方链接**：请见 [`06-creator-brief/fact-sheet-zh.md`](06-creator-brief/fact-sheet-zh.md) 与 [`06-creator-brief/links-and-handles.md`](06-creator-brief/links-and-handles.md)。

---

## 🤝 互动与补充素材需求

如果你在制作评测视频或长文时需要**特定角度的 3D 渲染图、特定功能录屏、或横/竖屏自定义构图**，欢迎直接提 [Issue](https://github.com/GHSaiMo/multigravity-media-kit/issues) 或在 X 上 `@MultigravityApp`——作品发布后也欢迎 `@` 我们转发助力！
