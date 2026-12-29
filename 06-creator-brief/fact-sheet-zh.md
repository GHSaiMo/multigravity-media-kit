# Multigravity 创作者事实速查表（Fact Sheet · 中文）

> 面向视频 UP 主、X / 小红书 / 即刻博主、技术媒体与播客创作者。所有技术口径均已核实，可直接引用或改写成口播稿，避免“说错架构被评论区纠偏”。

---

## 一、一句话定位（3 种长度）

- **15 字超短句**：Google Antigravity 的开源原生移动伴侣。
- **35 字标准句**：Multigravity 是一款 MIT 开源的原生多端伴侣，让你离开电脑后也能在 iPhone、iPad、Apple Watch 和 Android 上掌控 Google Antigravity。
- **60 字卖点句**：不用守在电脑前干等 AI 跑任务——Multigravity 把 Google Antigravity 装进手机和手表，支持灵动岛 / 锁屏 / Apple Watch 一键审批、5h / 每周额度小组件、定时预约卡点与外链协作。

---

## 二、核心亮点（适合 60 秒 ~ 3 分钟评测 / 种草）

1. **全平台真原生（非套壳网页）**
   - 覆盖 **iOS 17+ / iPadOS 17+ / watchOS 11+ / iPhone Duo 折叠屏 / Android 8.0+ / Web PWA**；
   - 已正式上架 **Apple App Store** 与 **Google Play**，并提供 GitHub Direct APK；
   - 内置 **离线 Demo Mode（5 秒体验模式）**，未连电脑也能先点开体验完整 UI（适合录屏演示）。
2. **离开工位不中断：灵动岛、锁屏与 Apple Watch 审批**
   - AI 要执行高危终端命令或写文件时，手机原生 APNs / FCM 推送直达；
   - 支持在 **灵动岛长按展开、锁屏 Live Activity、CarPlay 或 Apple Watch 抬腕** 直接点 Allow / Deny；
   - 完整支持 Plan 评审与一键 `Proceed`、Mermaid 流程图离线渲染、Diff 代码变更抽屉与 Git Commit / Push。
3. **5 小时滚动 & 每周额度监控（全端小组件）**
   - iOS 桌面/锁屏/StandBy/CarPlay、Apple Watch 表盘复杂功能、Android 桌面小组件实时看 Gemini / Claude 5h 与 7d 剩余额度与倒计时；
   - 内置 **20 周 Token 消耗热力图**、缓存命中率分析、额度重置保险库与多账号一键切换。
4. **v1.4.0 杀手级新特性**
   - **会话内定时预约发送**：内置「下次 5h 重置 `+1m`」卡点预设，独立指定模型与锁定附件，自带 20 分钟宿主机休眠宽限防半夜乱发；
   - **从此处分享对话（外链协作）**：长按任意消息截断前文生成限时外链（30m / 1h / 2h / 6h），队友浏览器免装免登录即可实时围观或协作，默认锁定审批门禁，随时可切权限或撤销；
   - **自动防失忆压缩 + PreInvocation Hook 回灌**：长对话触及 200K 上下文或缓存即将冷掉时，经 10 道安全门禁自动压缩并通过本机 Hook 把目标、摘要、活跃文件回灌给下一轮；
   - **原生浅色模式 + 20 国语言全端覆盖**。
5. **多 Agent Swarm、工作流与全双工语音**
   - 原生支持 `/swarm` 协同看板、并发子代理（`run_workflow`）流水线可视化、实时 PTY 终端、全双工语音通话（iOS 含硬件级回声消除 AEC）。

---

## 三、架构与安全口径（严禁误述的红线）

- ✅ **正确口径**：
  - 本地优先架构：在运行 Google Antigravity 的电脑/服务器上运行轻量 Go 网关（`mgy`），手机通过 **局域网 / Tailscale / IPv6 / 端到端加密（E2EE）中继** 连接你自己的工作区；
  - **手机端不保存 Google 账号密码**，中继节点零知识无法解密对话内容，也可完全自建私有中继；
  - 项目为 **独立开源项目（MIT 协议）**，与 Google 官方无隶属关系。
- ❌ **严禁误述**：
  - 请勿将其描述为“账号反代”、“白嫖接口”、“绕过限流/破解工具”或“Google 官方 App”。

---

## 四、3 步极简安装（可直接放进视频简介/置顶评论）

1. **宿主机装网关**（保持桌面端 Antigravity 登录，或启动无头 CLI 服务）：
   - macOS / Linux（Homebrew）：`brew install GHSaiMo/tap/mgy`
   - macOS / Linux 一键脚本：`curl -fsSL https://raw.githubusercontent.com/GHSaiMo/antigravity-mobile/main/scripts/install.sh | bash`
   - Windows PowerShell：见 `https://multigravity.app/` 或 GitHub Releases
2. **启动网关**：终端运行 `mgy`（首次启动自动输出一次性 5 分钟有效配对二维码）；
3. **手机扫码配对**：App Store / Google Play 搜索 **Multigravity** 扫码即连。
