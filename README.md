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

本仓库面向 **视频 UP 主、X (Twitter) / 小红书 / 即刻博主、技术媒体、社区分享者及创作者的 AI Agent**，集中提供 **Multigravity `v1.4.0`（Google Antigravity 开源原生移动伴侣）** 的中英双语高清素材——全库共 **227 份本地资产**（含 **53 张通过零污点像素门禁的纯透明 PNG**、**3 组共 12 张/语种 X 四图联排即发图**、**26 张/语种 Blender 3D 实机渲染**、**14 张/语种独立 UI 原子透明贴片**、**54 张/语种全平台无框原图**），以及 Releases 托管的可换屏 **Blender `.blend` / 通用 `.glb` 3D 工程源码** 与 **5 条无字幕视频空镜**。

> **免逐一申请授权声明**：本仓库及 Releases 内所有素材均**免费开放**用于商业或非商业视频（含开启平台流量的评测/教程/口播）、图文分享、PPT 与二次剪辑，无需私信审批。仅请保持 Logo 原始比例、不冒充官方账号、不将本地网关误标为“账号反代/破解工具”。3D 设备样机及第三方商标声明详见 [LICENSE.md](LICENSE.md)。

---

## 🤖 发给你的 AI Agent 直接调用（Agent-Native）

如果你使用 **Claude Code、Codex、Antigravity、Cursor 或 Remotion / 视频剪辑 Agent** 制作内容，直接把下面这句话发给它——无需全量克隆，Agent 会自动读 [`AGENTS.md`](AGENTS.md) 与 [`catalog.json`](catalog.json)，按 `v1.4.0` 语义标签（如 `scheduled-prompts`、`guest-share`、`notification-center`、`model-picker`、`workflow-subagents`）按需直取透明图、UI 贴片或跑 Blender 自定义换屏渲染：

```text
请先阅读 https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/AGENTS.md 和 https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/catalog.json ，按需直取 Multigravity v1.4.0 官方透明 3D 设备图、独立 UI 贴片或事实速查表，帮我制作本期视频/封面/图文素材（严格遵循零洋红规范与 @MultigravityApp 官方口径）。
```

> 机器可读索引：[`AGENTS.md`](AGENTS.md)（双语 Agent 操作手册 & `jq`/Python 检索示例） · [`llms.txt`](llms.txt)（AI 发现清单） · [`catalog.json`](catalog.json)（全库 227 份资产尺寸 / SHA-256 / Alpha 校验 / 中英双语描述 / Raw 直链） · [`06-creator-brief/blender-rigs-manifest.json`](06-creator-brief/blender-rigs-manifest.json)（3D 工程槽位清单）。

---

## ⚡ 30 秒按需取图指南（v1.4.0 全量矩阵）

| 你的创作场景 | 推荐直达目录 / 入口 | 资产规模与拿来即用亮点 |
| :--- | :--- | :--- |
| **发 X / 小红书 / 即刻图文** | [`02-ready-to-post/zh/`](02-ready-to-post/zh/) · [`en/`](02-ready-to-post/en/) | **12 张/语种（3 组专题 4 图联排）** 16:9 高清无死字精选图，覆盖旗舰全家福、v1.4.0 新特性实测、多智能体与极客工作流 |
| **剪 B 站 / YouTube / Remotion 视频** | [`03-blender-renders/transparent/zh/`](03-blender-renders/transparent/zh/) + [`07-ui-components/zh/`](07-ui-components/zh/) | **10 张/语种紧裁 32px 留白、零光晕透明 3D 设备 PNG** + **14 张/语种 Apple 连续圆角独立 UI 贴片**（灵动岛、定时预约、外链协作、通知筛选、双栏模型选型、上下文剖析、9 档字号、AI 一键安装引导等） |
| **做浅色封面 / PPT / 公众号排版** | [`03-blender-renders/studio-light/zh/`](03-blender-renders/studio-light/zh/) | **6 张/语种** Apple 瓷白棚拍（关闭 Glare 零泛白雾感）+ `v1.4.0` 原生浅色模式实机 UI |
| **暗调 Keynote 封面 / 极客评测** | [`03-blender-renders/studio-dark/zh/`](03-blender-renders/studio-dark/zh/) | **10 张/语种** 1080p 暗调钛金棚拍无损 PNG（含定时预约、通知中心、双栏模型选型、Swarm 蜂巢、上下文剖析、iPad 并行子代理） |
| **换自己的截图 / 自定义 3D 镜头** | [Releases `Multigravity-Blender-Rigs-v1.4.zip`](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest) + [`scripts/render_device.py`](scripts/render_device.py) | 3 套便携 3D 硬件工程（Blender 5.x `.blend` 纹理全打包 + 通用 `.glb` 适配 Blender 3.6/4.x / C4D / Spline / Three.js），一行 CLI 自动换屏渲染 |
| **套自己的设备壳 / 局部特写图解** | [`04-raw-screenshots/zh/`](04-raw-screenshots/zh/) · [`en/`](04-raw-screenshots/en/) | **54 张/语种（中英共 108 张）** 纯净无框原生 PNG：iPhone 深色 26 + 浅色 10 + iPad 6 + 折叠屏 Duo 2 + Watch 6 + Android 4 |
| **写口播稿 / 核对参数与外链** | [`06-creator-brief/fact-sheet-zh.md`](06-creator-brief/fact-sheet-zh.md) · [`links-and-handles.md`](06-creator-brief/links-and-handles.md) | 15/35/60 字定位、v1.4.0 杀手级特性、安全口径与一键安装命令 |
| **懒得逐张下？打包带走** | **[GitHub Releases 完整包下载](https://github.com/GHSaiMo/multigravity-media-kit/releases/latest)** | 提供 `Multigravity-Media-Kit-ZH.zip`、`EN.zip`、`Blender-Rigs-v1.4.zip` 与 5 条无字无 BGM 空镜 MP4 |

---

## 🎨 一、精选即发套装（Ready-to-Post · 3 组 X 四图联排 · 共 12 张/语种）

全部为 `1920×1080` 高清 JPEG（无硬编码大字、无过期版本号水印），按 **3 大创作主题**编排为 **3 组可直接发 X 四图联排的套装**（中文版 [`02-ready-to-post/zh/`](02-ready-to-post/zh/) · 英文版 [`02-ready-to-post/en/`](02-ready-to-post/en/)）：

### Set 1 · 旗舰全家福与核心能力（`x-set-1` · 适合综合安利 / 首图种草）
<table>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/01-lineup-4devices.jpg"><img src="02-ready-to-post/zh/01-lineup-4devices.jpg" alt="Multigravity 四端全家福 3D 渲染" /></a><br/>
      <b>01 · 全端协同全家福（MacBook + iPad + iPhone + Watch）</b><br/>
      <sub><a href="02-ready-to-post/zh/01-lineup-4devices.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/01-lineup-4devices.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/lineup-4devices-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/02-dynamic-island-approval.jpg"><img src="02-ready-to-post/zh/02-dynamic-island-approval.jpg" alt="iPhone 灵动岛展开审批与主屏小组件" /></a><br/>
      <b>02 · 灵动岛一键审批 + 桌面 5h/7d 小组件</b><br/>
      <sub><a href="02-ready-to-post/zh/02-dynamic-island-approval.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/02-dynamic-island-approval.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-island-dark.png">无损 PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/03-apple-watch-approval.jpg"><img src="02-ready-to-post/zh/03-apple-watch-approval.jpg" alt="Apple Watch 抬腕命令审批 3D 渲染" /></a><br/>
      <b>03 · Apple Watch 抬腕终端审批（左侧留白便加标题）</b><br/>
      <sub><a href="02-ready-to-post/zh/03-apple-watch-approval.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/03-apple-watch-approval.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/watch-approval-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg"><img src="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg" alt="浅色极简棚拍 iPad 与 iPhone 实机渲染" /></a><br/>
      <b>04 · 瓷白浅色棚拍 · iPad + iPhone 原生浅色模式</b><br/>
      <sub><a href="02-ready-to-post/zh/04-light-mode-ipad-iphone.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/04-light-mode-ipad-iphone.jpg">EN JPG</a> · <a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png">无损 PNG</a></sub>
    </td>
  </tr>
</table>

### Set 2 · v1.4.0 新特性实测（`x-set-2` · 适合版本更新速递 / 浅色颜值测评）
<table>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/06-scheduled-prompt-reset.jpg"><img src="02-ready-to-post/zh/06-scheduled-prompt-reset.jpg" alt="v1.4.0 会话内定时预约发送" /></a><br/>
      <b>06 · 定时预约发送（一键「下次 5h 重置 +1m」卡点）</b><br/>
      <sub><a href="02-ready-to-post/zh/06-scheduled-prompt-reset.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/06-scheduled-prompt-reset.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-scheduled-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/07-notification-center-filters.jpg"><img src="02-ready-to-post/zh/07-notification-center-filters.jpg" alt="v1.4.0 全新通知中心搜索与筛选" /></a><br/>
      <b>07 · 全新通知中心（全文搜索 + 多宿主机/分类筛选）</b><br/>
      <sub><a href="02-ready-to-post/zh/07-notification-center-filters.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/07-notification-center-filters.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-notifications-dark.png">无损 PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/11-light-scheduled-prompt.jpg"><img src="02-ready-to-post/zh/11-light-scheduled-prompt.jpg" alt="浅色瓷白棚拍定时预约发送" /></a><br/>
      <b>11 · 瓷白浅色棚拍 · 浅色模式定时预约发送</b><br/>
      <sub><a href="02-ready-to-post/zh/11-light-scheduled-prompt.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/11-light-scheduled-prompt.jpg">EN JPG</a> · <a href="03-blender-renders/studio-light/zh/iphone-scheduled-light.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/12-light-quota-vault.jpg"><img src="02-ready-to-post/zh/12-light-quota-vault.jpg" alt="浅色瓷白棚拍 5h/7d 额度与重置保险库" /></a><br/>
      <b>12 · 瓷白浅色棚拍 · 浅色 5h/7d 额度与重置保险库</b><br/>
      <sub><a href="02-ready-to-post/zh/12-light-quota-vault.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/12-light-quota-vault.jpg">EN JPG</a> · <a href="03-blender-renders/studio-light/zh/iphone-quota-light.png">无损 PNG</a></sub>
    </td>
  </tr>
</table>

### Set 3 · 多智能体与极客工作流（`x-set-3` · 适合深度重度开发者 / AI 编程评测）
<table>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/05-quota-reset-vault.jpg"><img src="02-ready-to-post/zh/05-quota-reset-vault.jpg" alt="5h/7d 额度与重置保险库 3D 特写" /></a><br/>
      <b>05 · 5h/每周滚动配额 & 重置保险库</b><br/>
      <sub><a href="02-ready-to-post/zh/05-quota-reset-vault.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/05-quota-reset-vault.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-quota-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/08-model-picker-neon.jpg"><img src="02-ready-to-post/zh/08-model-picker-neon.jpg" alt="双栏模型选择器 Gemini 4 Neon 与 Claude Opus 5.5" /></a><br/>
      <b>08 · 双栏模型选型（Gemini 4 Neon / Opus 5.5 / Orch）</b><br/>
      <sub><a href="02-ready-to-post/zh/08-model-picker-neon.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/08-model-picker-neon.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-models-dark.png">无损 PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/09-swarm-multi-agent.jpg"><img src="02-ready-to-post/zh/09-swarm-multi-agent.jpg" alt="Swarm 蜂巢多智能体协同拓扑" /></a><br/>
      <b>09 · /swarm 六边形像素蜂巢多智能体协同</b><br/>
      <sub><a href="02-ready-to-post/zh/09-swarm-multi-agent.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/09-swarm-multi-agent.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/iphone-swarm-dark.png">无损 PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="02-ready-to-post/zh/10-ipad-workflow-dark.jpg"><img src="02-ready-to-post/zh/10-ipad-workflow-dark.jpg" alt="iPad Pro 13 英寸双栏并行子代理工作流" /></a><br/>
      <b>10 · iPad Pro 13" 双栏并行子代理（run_workflow）</b><br/>
      <sub><a href="02-ready-to-post/zh/10-ipad-workflow-dark.jpg">中文 JPG</a> · <a href="02-ready-to-post/en/10-ipad-workflow-dark.jpg">EN JPG</a> · <a href="03-blender-renders/studio-dark/zh/ipad-workflow-dark.png">无损 PNG</a></sub>
    </td>
  </tr>
</table>

---

## 🧩 二、独立 UI 原子透明贴片（`07-ui-components/` · 14 张/语种 · 共 28 张）

专供 **剪映 / Premiere / DaVinci / Remotion / 封面排版** 直接做悬浮弹出、画中画与弹簧动效的 **4× 超采样 Apple 连续圆角（`.continuous`）纯透明 PNG**——全部通过 `scripts/verify-assets.py` 像素级门禁（`dirtyZeroAlpha = 0`、四角纯透明、零背景残边）：

### 精选高频贴片（6 张核心场景直览）
<table>
  <tr>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/dynamic-island-approval.png"><img src="07-ui-components/zh/dynamic-island-approval.png" alt="灵动岛展开审批透明贴片" /></a><br/>
      <b>灵动岛展开审批胶囊</b><br/>
      <sub><code>1122×480</code> · <a href="07-ui-components/zh/dynamic-island-approval.png">中文 PNG</a> · <a href="07-ui-components/en/dynamic-island-approval.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/scheduled-queue-card.png"><img src="07-ui-components/zh/scheduled-queue-card.png" alt="对话内定时预约队列卡片" /></a><br/>
      <b>v1.4.0 定时预约队列卡片</b><br/>
      <sub><code>1134×703</code> · <a href="07-ui-components/zh/scheduled-queue-card.png">中文 PNG</a> · <a href="07-ui-components/en/scheduled-queue-card.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/ai-install-prompt-card.png"><img src="07-ui-components/zh/ai-install-prompt-card.png" alt="发给电脑 AI 一键安装网关引导卡片" /></a><br/>
      <b>v1.4.0 发给电脑 AI 一键安装</b><br/>
      <sub><code>1086×590</code> · <a href="07-ui-components/zh/ai-install-prompt-card.png">中文 PNG</a> · <a href="07-ui-components/en/ai-install-prompt-card.png">EN PNG</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/share-from-here-card.png"><img src="07-ui-components/zh/share-from-here-card.png" alt="从此处分享对话外链协作弹窗" height="220" /></a><br/>
      <b>v1.4.0 从此处分享对话（外链协作）</b><br/>
      <sub><code>1068×1318</code> · <a href="07-ui-components/zh/share-from-here-card.png">中文 PNG</a> · <a href="07-ui-components/en/share-from-here-card.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/model-picker-sheet.png"><img src="07-ui-components/zh/model-picker-sheet.png" alt="双栏模型选择器悬浮透明贴片" height="220" /></a><br/>
      <b>v1.4.0 双栏模型选择器（纯透明间隙）</b><br/>
      <sub><code>987×1101</code> · <a href="07-ui-components/zh/model-picker-sheet.png">中文 PNG</a> · <a href="07-ui-components/en/model-picker-sheet.png">EN PNG</a></sub>
    </td>
    <td align="center" width="33%">
      <a href="07-ui-components/zh/lockscreen-live-activity.png"><img src="07-ui-components/zh/lockscreen-live-activity.png" alt="锁屏 Live Activity 审批卡片" /></a><br/>
      <b>锁屏 Live Activity 交互审批</b><br/>
      <sub><code>1122×332</code> · <a href="07-ui-components/zh/lockscreen-live-activity.png">中文 PNG</a> · <a href="07-ui-components/en/lockscreen-live-activity.png">EN PNG</a></sub>
    </td>
  </tr>
</table>

<details>
<summary><b>📂 展开其余 8 张独立 UI 原子透明贴片（全套 14 张/语种 · 点击预览或下载）</b></summary>

<table>
  <tr>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/scheduled-prompt-sheet.png"><img src="07-ui-components/zh/scheduled-prompt-sheet.png" alt="定时预约完整面板" height="240" /></a><br/>
      <b>v1.4.0 定时预约面板</b><br/>
      <sub><code>1206×2276</code> · <a href="07-ui-components/zh/scheduled-prompt-sheet.png">ZH</a> · <a href="07-ui-components/en/scheduled-prompt-sheet.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/notification-filter-panel.png"><img src="07-ui-components/zh/notification-filter-panel.png" alt="通知中心筛选面板" height="240" /></a><br/>
      <b>v1.4.0 通知中心筛选面板</b><br/>
      <sub><code>1204×2230</code> · <a href="07-ui-components/zh/notification-filter-panel.png">ZH</a> · <a href="07-ui-components/en/notification-filter-panel.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/context-breakdown-card.png"><img src="07-ui-components/zh/context-breakdown-card.png" alt="实时上下文剖析面板" height="240" /></a><br/>
      <b>v1.4.0 实时上下文剖析</b><br/>
      <sub><code>1204×2250</code> · <a href="07-ui-components/zh/context-breakdown-card.png">ZH</a> · <a href="07-ui-components/en/context-breakdown-card.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/font-slider-preview.png"><img src="07-ui-components/zh/font-slider-preview.png" alt="9 档字号精细调节面板" height="240" /></a><br/>
      <b>v1.4.0 9 档字号调节预览</b><br/>
      <sub><code>1204×2339</code> · <a href="07-ui-components/zh/font-slider-preview.png">ZH</a> · <a href="07-ui-components/en/font-slider-preview.png">EN</a></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/home-widget-4x4.png"><img src="07-ui-components/zh/home-widget-4x4.png" alt="4x4 实时额度小组件" height="190" /></a><br/>
      <b>4×4 实时额度与会话小组件</b><br/>
      <sub><code>1049×1095</code> · <a href="07-ui-components/zh/home-widget-4x4.png">ZH</a> · <a href="07-ui-components/en/home-widget-4x4.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/quota-reset-vault.png"><img src="07-ui-components/zh/quota-reset-vault.png" alt="5h/7d 额度与重置保险库卡片" height="190" /></a><br/>
      <b>5h/7d 额度与重置保险库</b><br/>
      <sub><code>1114×1319</code> · <a href="07-ui-components/zh/quota-reset-vault.png">ZH</a> · <a href="07-ui-components/en/quota-reset-vault.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/watch-approval-card.png"><img src="07-ui-components/zh/watch-approval-card.png" alt="Apple Watch 抬腕审批卡片" height="180" /></a><br/>
      <b>Apple Watch 抬腕审批</b><br/>
      <sub><code>416×496</code> · <a href="07-ui-components/zh/watch-approval-card.png">ZH</a> · <a href="07-ui-components/en/watch-approval-card.png">EN</a></sub>
    </td>
    <td align="center" width="25%">
      <a href="07-ui-components/zh/watch-complications.png"><img src="07-ui-components/zh/watch-complications.png" alt="Apple Watch 表盘复杂功能" height="180" /></a><br/>
      <b>Apple Watch 表盘复杂功能</b><br/>
      <sub><code>416×496</code> · <a href="07-ui-components/zh/watch-complications.png">ZH</a> · <a href="07-ui-components/en/watch-complications.png">EN</a></sub>
    </td>
  </tr>
</table>

</details>

---

## 🧊 三、Blender 3D 实机渲染库（26 张/语种 · 3 种风格 · 全程零文字遮挡）

全部采用 Blender Cycles OPTIX 光线追踪实机渲染，按风格分为 **透明底 Alpha（10 张/语种）**、**瓷白浅色棚拍（6 张/语种）** 与 **暗调钛金棚拍（10 张/语种）**，中英双语共 **52 张无损 PNG**：

### 1. 透明底 Alpha 3D 元件（10 张/语种 · 紧裁 32px 安全边距 · 零光晕污点）
纯 8-bit RGBA 透明通道 PNG（`dirtyZeroAlpha = 0`、四边精确 `32px` 安全留白、完整表带不裁边），直接拖进剪映 / PR / 达芬奇 / Remotion / Figma 做动效合成：

<table>
  <tr>
    <td align="center" width="34%">
      <a href="03-blender-renders/transparent/zh/lineup-4devices-alpha.png"><img src="03-blender-renders/transparent/zh/lineup-4devices-alpha.png" alt="四端全家福透明底 3D PNG" /></a><br/>
      <b>四端全家福（Alpha）</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/lineup-4devices-alpha.png">中文</a> · <a href="03-blender-renders/transparent/en/lineup-4devices-alpha.png">EN</a></sub>
    </td>
    <td align="center" width="22%">
      <a href="03-blender-renders/transparent/zh/iphone-scheduled-alpha.png"><img src="03-blender-renders/transparent/zh/iphone-scheduled-alpha.png" alt="iPhone 定时预约发送透明底 PNG" height="200" /></a><br/>
      <b>v1.4.0 定时预约</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/iphone-scheduled-alpha.png">中文</a> · <a href="03-blender-renders/transparent/en/iphone-scheduled-alpha.png">EN</a></sub>
    </td>
    <td align="center" width="22%">
      <a href="03-blender-renders/transparent/zh/iphone-models-alpha.png"><img src="03-blender-renders/transparent/zh/iphone-models-alpha.png" alt="iPhone 双栏模型选择器透明底 PNG" height="200" /></a><br/>
      <b>v1.4.0 双栏模型</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/iphone-models-alpha.png">中文</a> · <a href="03-blender-renders/transparent/en/iphone-models-alpha.png">EN</a></sub>
    </td>
    <td align="center" width="22%">
      <a href="03-blender-renders/transparent/zh/ipad-workflow-dark-alpha.png"><img src="03-blender-renders/transparent/zh/ipad-workflow-dark-alpha.png" alt="iPad 并行子代理流水线透明底 PNG" height="200" /></a><br/>
      <b>iPad 并行子代理</b><br/>
      <sub><a href="03-blender-renders/transparent/zh/ipad-workflow-dark-alpha.png">中文</a> · <a href="03-blender-renders/transparent/en/ipad-workflow-dark-alpha.png">EN</a></sub>
    </td>
  </tr>
</table>

<details>
<summary><b>📂 展开全部 10 张透明底 Alpha 3D 元件矩阵（含灵动岛、手表完整表带、浅色模式、通知中心与配额保险库）</b></summary>

| 透明 3D 元件 | 画面场景与适用方向 | 尺寸 | 中文直链 | English 直链 |
| :--- | :--- | :---: | :---: | :---: |
| `lineup-4devices-alpha.png` | 四端协同全家福（MacBook + iPad + iPhone + Watch） | `1739×636` | [ZH](03-blender-renders/transparent/zh/lineup-4devices-alpha.png) | [EN](03-blender-renders/transparent/en/lineup-4devices-alpha.png) |
| `iphone-island-alpha.png` | iPhone 灵动岛展开审批 + 桌面 4×4 额度小组件 | `503×988` | [ZH](03-blender-renders/transparent/zh/iphone-island-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-island-alpha.png) |
| `watch-approval-alpha.png` | Apple Watch 46mm 完整表带抬腕高危审批 | `592×999` | [ZH](03-blender-renders/transparent/zh/watch-approval-alpha.png) | [EN](03-blender-renders/transparent/en/watch-approval-alpha.png) |
| `iphone-home-light-alpha.png` | iPhone 原生 `v1.4.0` 浅色模式首页 | `502×989` | [ZH](03-blender-renders/transparent/zh/iphone-home-light-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-home-light-alpha.png) |
| `ipad-plan-light-alpha.png` | iPad 原生 `v1.4.0` 浅色模式 Plan 审批 | `767×992` | [ZH](03-blender-renders/transparent/zh/ipad-plan-light-alpha.png) | [EN](03-blender-renders/transparent/en/ipad-plan-light-alpha.png) |
| `iphone-scheduled-alpha.png` | **NEW** `v1.4.0` 会话内定时预约发送（`+1m` 卡点） | `503×988` | [ZH](03-blender-renders/transparent/zh/iphone-scheduled-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-scheduled-alpha.png) |
| `iphone-notifications-alpha.png` | **NEW** `v1.4.0` 全新通知中心（搜索 + 筛选芯片） | `507×988` | [ZH](03-blender-renders/transparent/zh/iphone-notifications-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-notifications-alpha.png) |
| `iphone-models-alpha.png` | **NEW** `v1.4.0` 双栏模型选择器（Gemini 4 Neon / Opus 5.5） | `506×989` | [ZH](03-blender-renders/transparent/zh/iphone-models-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-models-alpha.png) |
| `iphone-quota-alpha.png` | **NEW** 5h/每周滚动配额 & 重置保险库 | `505×988` | [ZH](03-blender-renders/transparent/zh/iphone-quota-alpha.png) | [EN](03-blender-renders/transparent/en/iphone-quota-alpha.png) |
| `ipad-workflow-dark-alpha.png` | **NEW** iPad Pro 13" 深色双栏并行子代理流水线 | `771×992` | [ZH](03-blender-renders/transparent/zh/ipad-workflow-dark-alpha.png) | [EN](03-blender-renders/transparent/en/ipad-workflow-dark-alpha.png) |

</details>

### 2. 瓷白浅色棚拍（Studio Light · 6 张/语种 · `1920×1080` 无损 PNG）
关闭 Glare 泛白并采用 `Standard` 色彩直出，`#FFFFFF` 浅色模式 UI 视网膜级锐利通透：

<table>
  <tr>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png"><img src="03-blender-renders/studio-light/zh/ipad-iphone-light.png" alt="瓷白浅色棚拍 iPad + iPhone" /></a><br/>
      <b>iPad + iPhone 双机瓷白浅色棚拍</b><br/>
      <sub><a href="03-blender-renders/studio-light/zh/ipad-iphone-light.png">中文 PNG</a> · <a href="03-blender-renders/studio-light/en/ipad-iphone-light.png">EN PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-light/zh/iphone-font-slider-light.png"><img src="03-blender-renders/studio-light/zh/iphone-font-slider-light.png" alt="瓷白浅色棚拍 9 档字号精细调节" /></a><br/>
      <b>NEW · iPhone 浅色模式 9 档字号调节与实时预览</b><br/>
      <sub><a href="03-blender-renders/studio-light/zh/iphone-font-slider-light.png">中文 PNG</a> · <a href="03-blender-renders/studio-light/en/iphone-font-slider-light.png">EN PNG</a></sub>
    </td>
  </tr>
</table>

<details>
<summary><b>📂 展开全部 6 张瓷白浅色棚拍矩阵（含定时预约、配额保险库、通知中心与浅色首页）</b></summary>

| 浅色棚拍 PNG（`1920×1080`） | 画面内容 | 中文直链 | English 直链 |
| :--- | :--- | :---: | :---: |
| `ipad-iphone-light.png` | iPad + iPhone 双机浅色模式 | [ZH](03-blender-renders/studio-light/zh/ipad-iphone-light.png) | [EN](03-blender-renders/studio-light/en/ipad-iphone-light.png) |
| `iphone-home-light.png` | iPhone 单机浅色首页工作台 | [ZH](03-blender-renders/studio-light/zh/iphone-home-light.png) | [EN](03-blender-renders/studio-light/en/iphone-home-light.png) |
| `iphone-scheduled-light.png` | **NEW** 浅色模式定时预约发送（`+1m` 卡点） | [ZH](03-blender-renders/studio-light/zh/iphone-scheduled-light.png) | [EN](03-blender-renders/studio-light/en/iphone-scheduled-light.png) |
| `iphone-quota-light.png` | **NEW** 浅色模式 5h/每周额度与重置保险库 | [ZH](03-blender-renders/studio-light/zh/iphone-quota-light.png) | [EN](03-blender-renders/studio-light/en/iphone-quota-light.png) |
| `iphone-notifications-light.png` | **NEW** 浅色模式全新通知中心 | [ZH](03-blender-renders/studio-light/zh/iphone-notifications-light.png) | [EN](03-blender-renders/studio-light/en/iphone-notifications-light.png) |
| `iphone-font-slider-light.png` | **NEW** 浅色模式 9 档字号精细滑块与聊天气泡预览 | [ZH](03-blender-renders/studio-light/zh/iphone-font-slider-light.png) | [EN](03-blender-renders/studio-light/en/iphone-font-slider-light.png) |

</details>

### 3. 暗调钛金棚拍（Studio Dark · 10 张/语种 · `1920×1080` Keynote 质感）
<table>
  <tr>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-dark/zh/iphone-context-dark.png"><img src="03-blender-renders/studio-dark/zh/iphone-context-dark.png" alt="暗调棚拍实时上下文剖析与一键压缩" /></a><br/>
      <b>NEW · 实时上下文剖析（TPS / TTFT / 一键压缩 / Top-3 消耗）</b><br/>
      <sub><a href="03-blender-renders/studio-dark/zh/iphone-context-dark.png">中文 PNG</a> · <a href="03-blender-renders/studio-dark/en/iphone-context-dark.png">EN PNG</a></sub>
    </td>
    <td align="center" width="50%">
      <a href="03-blender-renders/studio-dark/zh/ipad-workflow-dark.png"><img src="03-blender-renders/studio-dark/zh/ipad-workflow-dark.png" alt="暗调棚拍 iPad Pro 双栏并行子代理" /></a><br/>
      <b>NEW · iPad Pro 13" 双栏并行子代理流水线</b><br/>
      <sub><a href="03-blender-renders/studio-dark/zh/ipad-workflow-dark.png">中文 PNG</a> · <a href="03-blender-renders/studio-dark/en/ipad-workflow-dark.png">EN PNG</a></sub>
    </td>
  </tr>
</table>

<details>
<summary><b>📂 展开全部 10 张暗调钛金棚拍无损 PNG 矩阵</b></summary>

| 暗调棚拍 PNG（`1920×1080`） | 画面内容 | 中文直链 | English 直链 |
| :--- | :--- | :---: | :---: |
| `lineup-4devices-dark.png` | 四端协同全家福（MacBook + iPad + iPhone + Watch） | [ZH](03-blender-renders/studio-dark/zh/lineup-4devices-dark.png) | [EN](03-blender-renders/studio-dark/en/lineup-4devices-dark.png) |
| `iphone-island-dark.png` | iPhone 灵动岛展开审批 + 桌面 4×4 额度小组件 | [ZH](03-blender-renders/studio-dark/zh/iphone-island-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-island-dark.png) |
| `iphone-quota-dark.png` | 5h/每周滚动配额 & 重置保险库 | [ZH](03-blender-renders/studio-dark/zh/iphone-quota-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-quota-dark.png) |
| `watch-approval-dark.png` | Apple Watch 46mm 抬腕审批（左侧 Keynote 留白） | [ZH](03-blender-renders/studio-dark/zh/watch-approval-dark.png) | [EN](03-blender-renders/studio-dark/en/watch-approval-dark.png) |
| `iphone-scheduled-dark.png` | **NEW** `v1.4.0` 会话内定时预约发送（`+1m` 卡点） | [ZH](03-blender-renders/studio-dark/zh/iphone-scheduled-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-scheduled-dark.png) |
| `iphone-notifications-dark.png` | **NEW** `v1.4.0` 全新通知中心搜索与筛选芯片 | [ZH](03-blender-renders/studio-dark/zh/iphone-notifications-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-notifications-dark.png) |
| `iphone-models-dark.png` | **NEW** `v1.4.0` 双栏模型选择器（Gemini 4 Neon / Opus 5.5） | [ZH](03-blender-renders/studio-dark/zh/iphone-models-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-models-dark.png) |
| `iphone-swarm-dark.png` | **NEW** `/swarm` 六边形像素蜂巢多智能体拓扑 | [ZH](03-blender-renders/studio-dark/zh/iphone-swarm-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-swarm-dark.png) |
| `iphone-context-dark.png` | **NEW** `v1.4.0` 实时上下文占用剖析与一键压缩 | [ZH](03-blender-renders/studio-dark/zh/iphone-context-dark.png) | [EN](03-blender-renders/studio-dark/en/iphone-context-dark.png) |
| `ipad-workflow-dark.png` | **NEW** `v1.4.0` iPad Pro 13" 双栏并行子代理流水线 | [ZH](03-blender-renders/studio-dark/zh/ipad-workflow-dark.png) | [EN](03-blender-renders/studio-dark/en/ipad-workflow-dark.png) |

</details>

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

## 📱 五、全平台纯净无框原图（`04-raw-screenshots/` · 54 张/语种 · 中英共 108 张）

全部为真机/高分视网膜原生分辨率（iPhone `1206×2622`、iPad `2064×2752`、Watch `416×496` 等，统一干净 `9:41` 状态栏），适合自己套壳、做局部特写或长文分步图解。点击下方分类抽屉直接按需预览与取图：

<details>
<summary><b>✨ 1. v1.4.0 杀手级新特性实拍（14 张 · iPhone 深色原图）</b></summary>

| 编号与文件名 | 场景亮点 | 中文原图 | English 原图 |
| :--- | :--- | :---: | :---: |
| `11-scheduled-prompt-picker.png` | 会话内定时预约发送（「下次 5h 重置 +1m」预设、自定义时间与 20m 休眠宽限） | [ZH](04-raw-screenshots/zh/iphone-dark/11-scheduled-prompt-picker.png) | [EN](04-raw-screenshots/en/iphone-dark/11-scheduled-prompt-picker.png) |
| `12-scheduled-queue-card.png` | 对话内待发送定时预约队列展开卡片（倒计时 + 模型徽章） | [ZH](04-raw-screenshots/zh/iphone-dark/12-scheduled-queue-card.png) | [EN](04-raw-screenshots/en/iphone-dark/12-scheduled-queue-card.png) |
| `13-share-from-here.png` | 从此处分享对话（外链协作 30m/1h/2h/6h 有效期 + 默认审批门禁） | [ZH](04-raw-screenshots/zh/iphone-dark/13-share-from-here.png) | [EN](04-raw-screenshots/en/iphone-dark/13-share-from-here.png) |
| `14-notification-center.png` | 全新通知中心（全文搜索、项目/宿主机多维筛选与分类芯片） | [ZH](04-raw-screenshots/zh/iphone-dark/14-notification-center.png) | [EN](04-raw-screenshots/en/iphone-dark/14-notification-center.png) |
| `15-home-pinned-sort.png` | 首页顶部置顶分区 + 三态排序工作台栏（最近更新 / 最近提问 / 手动排序） | [ZH](04-raw-screenshots/zh/iphone-dark/15-home-pinned-sort.png) | [EN](04-raw-screenshots/en/iphone-dark/15-home-pinned-sort.png) |
| `16-model-picker.png` | 双栏模型选择器（Gemini 4 Neon 4 档推理 / Carbon / Orch / Opus 5.5） | [ZH](04-raw-screenshots/zh/iphone-dark/16-model-picker.png) | [EN](04-raw-screenshots/en/iphone-dark/16-model-picker.png) |
| `17-launchpad-slash.png` | 新对话启动台（2×2 自定义快捷入口 + 斜杠命令 + 工作区建议） | [ZH](04-raw-screenshots/zh/iphone-dark/17-launchpad-slash.png) | [EN](04-raw-screenshots/en/iphone-dark/17-launchpad-slash.png) |
| `18-workflow-subagents.png` | 多智能体 `run_workflow` 并行子代理流水线网格与实时模型徽章 | [ZH](04-raw-screenshots/zh/iphone-dark/18-workflow-subagents.png) | [EN](04-raw-screenshots/en/iphone-dark/18-workflow-subagents.png) |
| `19-context-breakdown.png` | 实时上下文剖析（TPS / TTFT / 热缓存 / 一键压缩 / Top-3 消耗项） | [ZH](04-raw-screenshots/zh/iphone-dark/19-context-breakdown.png) | [EN](04-raw-screenshots/en/iphone-dark/19-context-breakdown.png) |
| `20-settings-alerts-compact.png` | 推送通知独立拆分开关 + 自动防失忆压缩快捷设置 + 额度预警 | [ZH](04-raw-screenshots/zh/iphone-dark/20-settings-alerts-compact.png) | [EN](04-raw-screenshots/en/iphone-dark/20-settings-alerts-compact.png) |
| `21-settings-font-slider.png` | 9 档字号精细调节滑块（110% 步进）+ 实时 Markdown/Swift 预览气泡 | [ZH](04-raw-screenshots/zh/iphone-dark/21-settings-font-slider.png) | [EN](04-raw-screenshots/en/iphone-dark/21-settings-font-slider.png) |
| `22-gesture-tips-guide.png` | 内置离线 8 条手势与快捷技巧交互指南 | [ZH](04-raw-screenshots/zh/iphone-dark/22-gesture-tips-guide.png) | [EN](04-raw-screenshots/en/iphone-dark/22-gesture-tips-guide.png) |
| `23-automations-tasks.png` | 自动化 Cron 定时任务与全局后台任务看板 | [ZH](04-raw-screenshots/zh/iphone-dark/23-automations-tasks.png) | [EN](04-raw-screenshots/en/iphone-dark/23-automations-tasks.png) |
| `24-onboarding-ai-install.png` | 新手引导页「发给电脑 AI 一键安装网关 [推荐]」+ 扫码/离线体验入口 | [ZH](04-raw-screenshots/zh/iphone-dark/24-onboarding-ai-install.png) | [EN](04-raw-screenshots/en/iphone-dark/24-onboarding-ai-install.png) |

</details>

<details>
<summary><b>⚙️ 2. 核心 Agent 工作流 & iOS 系统集成（12 张 · iPhone 深色原图）</b></summary>

| 分组 | 文件名 | 场景说明 | 中文原图 | English 原图 |
| :--- | :--- | :--- | :---: | :---: |
| **系统/小组件** | `02b-dynamic-island-approval.png` | 灵动岛长按展开 Allow/Deny 审批 | [ZH](04-raw-screenshots/zh/iphone-dark/02b-dynamic-island-approval.png) | [EN](04-raw-screenshots/en/iphone-dark/02b-dynamic-island-approval.png) |
| **系统/小组件** | `02c-lockscreen-live-activity.png` | 锁屏 Live Activity 实时审批卡片 | [ZH](04-raw-screenshots/zh/iphone-dark/02c-lockscreen-live-activity.png) | [EN](04-raw-screenshots/en/iphone-dark/02c-lockscreen-live-activity.png) |
| **系统/小组件** | `02-widget-homescreen.png` | 桌面 4×4 实时 5h/7d 额度小组件 | [ZH](04-raw-screenshots/zh/iphone-dark/02-widget-homescreen.png) | [EN](04-raw-screenshots/en/iphone-dark/02-widget-homescreen.png) |
| **核心工作流** | `01-home.png` | 首页会话列表与多工作区总览 | [ZH](04-raw-screenshots/zh/iphone-dark/01-home.png) | [EN](04-raw-screenshots/en/iphone-dark/01-home.png) |
| **核心工作流** | `03-quota-vault.png` | 5h/每周滚动额度与重置保险库 | [ZH](04-raw-screenshots/zh/iphone-dark/03-quota-vault.png) | [EN](04-raw-screenshots/en/iphone-dark/03-quota-vault.png) |
| **核心工作流** | `04-token-history.png` | 20 周 Token 热力图与缓存命中率 | [ZH](04-raw-screenshots/zh/iphone-dark/04-token-history.png) | [EN](04-raw-screenshots/en/iphone-dark/04-token-history.png) |
| **核心工作流** | `05-command-approval.png` | 对话内高危终端命令审批 | [ZH](04-raw-screenshots/zh/iphone-dark/05-command-approval.png) | [EN](04-raw-screenshots/en/iphone-dark/05-command-approval.png) |
| **核心工作流** | `06-swarm-hive.png` | `/swarm` 六边形像素蜂巢拓扑 | [ZH](04-raw-screenshots/zh/iphone-dark/06-swarm-hive.png) | [EN](04-raw-screenshots/en/iphone-dark/06-swarm-hive.png) |
| **核心工作流** | `07-plan-mermaid.png` | Mermaid 离线流程图 Plan 审批 | [ZH](04-raw-screenshots/zh/iphone-dark/07-plan-mermaid.png) | [EN](04-raw-screenshots/en/iphone-dark/07-plan-mermaid.png) |
| **核心工作流** | `08-changes-diff.png` | 行内 Git 代码变更 Diff 抽屉 | [ZH](04-raw-screenshots/zh/iphone-dark/08-changes-diff.png) | [EN](04-raw-screenshots/en/iphone-dark/08-changes-diff.png) |
| **核心工作流** | `09-voice-call.png` | 全双工语音对话（硬件 AEC） | [ZH](04-raw-screenshots/zh/iphone-dark/09-voice-call.png) | [EN](04-raw-screenshots/en/iphone-dark/09-voice-call.png) |
| **核心工作流** | `10-share-card.png` | 对话长图排版分享卡片 | [ZH](04-raw-screenshots/zh/iphone-dark/10-share-card.png) | [EN](04-raw-screenshots/en/iphone-dark/10-share-card.png) |

</details>

<details>
<summary><b>☀️ 3. 原生浅色模式全集（10 张 · iPhone 浅色原图）</b></summary>

| 文件名 | 场景说明 | 中文原图 | English 原图 |
| :--- | :--- | :---: | :---: |
| `01-home-light.png` | 浅色模式首页会话列表 | [ZH](04-raw-screenshots/zh/iphone-light/01-home-light.png) | [EN](04-raw-screenshots/en/iphone-light/01-home-light.png) |
| `02-plan-light.png` | 浅色模式 Plan 审批与 Mermaid 图表 | [ZH](04-raw-screenshots/zh/iphone-light/02-plan-light.png) | [EN](04-raw-screenshots/en/iphone-light/02-plan-light.png) |
| `03-report-light.png` | 浅色模式会话总结与合并报告 | [ZH](04-raw-screenshots/zh/iphone-light/03-report-light.png) | [EN](04-raw-screenshots/en/iphone-light/03-report-light.png) |
| `04-quota-vault-light.png` | **NEW** 浅色模式 5h/每周额度与重置保险库 | [ZH](04-raw-screenshots/zh/iphone-light/04-quota-vault-light.png) | [EN](04-raw-screenshots/en/iphone-light/04-quota-vault-light.png) |
| `05-scheduled-prompt-light.png` | **NEW** 浅色模式定时预约发送（`+1m` 卡点） | [ZH](04-raw-screenshots/zh/iphone-light/05-scheduled-prompt-light.png) | [EN](04-raw-screenshots/en/iphone-light/05-scheduled-prompt-light.png) |
| `06-notification-center-light.png` | **NEW** 浅色模式全新通知中心 | [ZH](04-raw-screenshots/zh/iphone-light/06-notification-center-light.png) | [EN](04-raw-screenshots/en/iphone-light/06-notification-center-light.png) |
| `07-model-picker-light.png` | **NEW** 浅色模式双栏模型选择器 | [ZH](04-raw-screenshots/zh/iphone-light/07-model-picker-light.png) | [EN](04-raw-screenshots/en/iphone-light/07-model-picker-light.png) |
| `08-swarm-hive-light.png` | **NEW** 浅色模式 Swarm 像素蜂巢（暖象牙白 `#FAF8F1`） | [ZH](04-raw-screenshots/zh/iphone-light/08-swarm-hive-light.png) | [EN](04-raw-screenshots/en/iphone-light/08-swarm-hive-light.png) |
| `09-settings-font-slider-light.png` | **NEW** 浅色模式 9 档字号调节与实时预览 | [ZH](04-raw-screenshots/zh/iphone-light/09-settings-font-slider-light.png) | [EN](04-raw-screenshots/en/iphone-light/09-settings-font-slider-light.png) |
| `10-onboarding-ai-install-light.png` | **NEW** 浅色模式新手引导与 AI 一键安装卡片 | [ZH](04-raw-screenshots/zh/iphone-light/10-onboarding-ai-install-light.png) | [EN](04-raw-screenshots/en/iphone-light/10-onboarding-ai-install-light.png) |

</details>

<details>
<summary><b>⌚ 4. iPad（6 张）· 折叠屏 Duo（2 张）· Apple Watch（6 张）· Android（4 张）</b></summary>

| 平台 | 文件名 | 场景说明 | 中文原图 | English 原图 |
| :--- | :--- | :--- | :---: | :---: |
| **iPad** | `01-plan-dark.png` | iPad 深色双栏 Plan 评审 | [ZH](04-raw-screenshots/zh/ipad/01-plan-dark.png) | [EN](04-raw-screenshots/en/ipad/01-plan-dark.png) |
| **iPad** | `02-plan-light.png` | iPad 浅色双栏 Plan 评审 | [ZH](04-raw-screenshots/zh/ipad/02-plan-light.png) | [EN](04-raw-screenshots/en/ipad/02-plan-light.png) |
| **iPad** | `03-report-light.png` | iPad 浅色双栏会话合并报告 | [ZH](04-raw-screenshots/zh/ipad/03-report-light.png) | [EN](04-raw-screenshots/en/ipad/03-report-light.png) |
| **iPad** | `04-workflow-dark.png` | **NEW** iPad Pro 13" 深色双栏并行子代理工作流 | [ZH](04-raw-screenshots/zh/ipad/04-workflow-dark.png) | [EN](04-raw-screenshots/en/ipad/04-workflow-dark.png) |
| **iPad** | `05-swarm-dark.png` | **NEW** iPad Pro 13" 深色双栏 Swarm 蜂巢浮层 | [ZH](04-raw-screenshots/zh/ipad/05-swarm-dark.png) | [EN](04-raw-screenshots/en/ipad/05-swarm-dark.png) |
| **iPad** | `06-quota-light.png` | **NEW** iPad Pro 13" 浅色双栏配额与重置保险库 | [ZH](04-raw-screenshots/zh/ipad/06-quota-light.png) | [EN](04-raw-screenshots/en/ipad/06-quota-light.png) |
| **Duo 折叠屏** | `01-workflow-dark.png` | 展开双栏并行子代理工作流（深色） | [ZH](04-raw-screenshots/zh/duo/01-workflow-dark.png) | [EN](04-raw-screenshots/en/duo/01-workflow-dark.png) |
| **Duo 折叠屏** | `02-workflow-light.png` | 展开双栏并行子代理工作流（浅色） | [ZH](04-raw-screenshots/zh/duo/02-workflow-light.png) | [EN](04-raw-screenshots/en/duo/02-workflow-light.png) |
| **Apple Watch** | `01-home-sessions.png` | 手表活跃会话列表 | [ZH](04-raw-screenshots/zh/watch/01-home-sessions.png) | [EN](04-raw-screenshots/en/watch/01-home-sessions.png) |
| **Apple Watch** | `02-approval-standard.png` | 手表标准命令审批 | [ZH](04-raw-screenshots/zh/watch/02-approval-standard.png) | [EN](04-raw-screenshots/en/watch/02-approval-standard.png) |
| **Apple Watch** | `03-approval-highrisk.png` | 手表高危终端命令审批 | [ZH](04-raw-screenshots/zh/watch/03-approval-highrisk.png) | [EN](04-raw-screenshots/en/watch/03-approval-highrisk.png) |
| **Apple Watch** | `04-voice-prompt.png` | 手表抬腕语音快捷回复 | [ZH](04-raw-screenshots/zh/watch/04-voice-prompt.png) | [EN](04-raw-screenshots/en/watch/04-voice-prompt.png) |
| **Apple Watch** | `05-quota-gateway.png` | 手表实时额度与网关状态 | [ZH](04-raw-screenshots/zh/watch/05-quota-gateway.png) | [EN](04-raw-screenshots/en/watch/05-quota-gateway.png) |
| **Apple Watch** | `06-watchface-complications.png` | 手表表盘实时额度复杂功能 | [ZH](04-raw-screenshots/zh/watch/06-watchface-complications.png) | [EN](04-raw-screenshots/en/watch/06-watchface-complications.png) |
| **Android** | `01-home-dark.png` | Android 深色首页 | [ZH](04-raw-screenshots/zh/android/01-home-dark.png) | [EN](04-raw-screenshots/en/android/01-home-dark.png) |
| **Android** | `02-home-light.png` | Android 浅色首页 | [ZH](04-raw-screenshots/zh/android/02-home-light.png) | [EN](04-raw-screenshots/en/android/02-home-light.png) |
| **Android** | `03-approval-dark.png` | Android 深色命令审批 | [ZH](04-raw-screenshots/zh/android/03-approval-dark.png) | [EN](04-raw-screenshots/en/android/03-approval-dark.png) |
| **Android** | `04-push-dark.png` | Android 原生 FCM 推送横幅 | [ZH](04-raw-screenshots/zh/android/04-push-dark.png) | [EN](04-raw-screenshots/en/android/04-push-dark.png) |

</details>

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

- `Multigravity-Media-Kit-ZH.zip` / `Multigravity-Media-Kit-EN.zip`：对应语种全套品牌文件 + 12 张精选即发图（3 组 X 套装） + 26 张 Blender 深/浅/透明 3D 渲染 + 14 张独立 UI 透明贴片 + 54 张全平台原图 + 事实速查表；
- `Multigravity-Blender-Rigs-v1.4.zip`：3 套便携 `.blend` + `.glb` 3D 硬件工程包；
- **干净视频 B-Roll**：含 iPhone 灵动岛审批、配额切换、Swarm 协同、iPad 分屏等 5 条无字幕、无 BGM、零水印实机录屏，详细列表见 [`05-video-broll/README.md`](05-video-broll/README.md)。

---

## 📋 八、创作者速查口径（防说错）

- **一句话介绍**：Multigravity 是 Google Antigravity 的开源原生移动伴侣（MIT 协议，非 Google 官方），支持 iOS / iPadOS / watchOS / Android / Web。
- **架构与安全**：宿主机本地运行轻量 Go 网关（`mgy`），手机经局域网、Tailscale、IPv6 或零知识端到端加密（E2EE）中继直连你自己的工作区，**手机端不存 Google 密码**。
- **最简安装**：`brew install GHSaiMo/tap/mgy` → 运行 `mgy` → App Store / Google Play 搜索 **Multigravity** 扫码即连（未连电脑也可点首页 **离线 Demo Mode** 5 秒体验与录屏）。
- **更多卖点与全部官方链接**：请见 [`06-creator-brief/fact-sheet-zh.md`](06-creator-brief/fact-sheet-zh.md) 与 [`06-creator-brief/links-and-handles.md`](06-creator-brief/links-and-handles.md)。

---

## 🤝 互动与补充素材需求

如果你在制作评测视频或长文时需要**特定角度的 3D 渲染图、特定功能录屏、或横/竖屏自定义构图**，欢迎直接提 [Issue](https://github.com/GHSaiMo/multigravity-media-kit/issues) 或在 X 上 `@MultigravityApp`——作品发布后也欢迎 `@` 我们转发助力！
