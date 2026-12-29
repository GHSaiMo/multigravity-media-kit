# Multigravity Creator Fact Sheet (English)

> Built for YouTubers, X/Twitter creators, tech reviewers, newsletter writers, and podcasters. Every claim below is verified against `v1.4.0` and safe to quote directly.

---

## 1. One-Liners (3 Lengths)

- **Short (10 words)**: The open-source native mobile companion for Google Antigravity.
- **Standard (26 words)**: Multigravity is an independent, MIT-licensed native companion for Google Antigravity across iOS, iPadOS, Apple Watch, Android, and Web — keep shipping when you step away from your desk.
- **Hook (40 words)**: Stop babysitting AI coding runs at your desk. Multigravity brings Google Antigravity to your phone and Apple Watch with Dynamic Island approvals, 5-hour/weekly quota widgets, scheduled "+1m after reset" sends, and live guest sharing links.

---

## 2. Key Highlights (60s–3m Video & Thread Talking Points)

1. **True Native Apps Across Every Screen**
   - Built natively for **iOS 17+, iPadOS 17+, watchOS 11+, iPhone Duo foldable, Android 8.0+, and Web / PWA**;
   - Live on the **Apple App Store** and **Google Play**, plus Direct APK on GitHub Releases;
   - Includes an offline **Demo Mode** so creators and first-time users can explore or record the full UI in 5 seconds without pairing a host.
2. **Off-Desk Approvals: Dynamic Island, Lock Screen & Apple Watch**
   - Native APNs / FCM push alerts the instant an agent requests high-risk shell execution or file writes;
   - Tap **Allow / Deny** directly from an expanded **Dynamic Island**, **Lock Screen Live Activity**, **CarPlay**, or **Apple Watch**;
   - Review implementation plans with offline Mermaid diagrams, inspect inline code diffs, tap `Proceed`, or Git Commit & Push on the go.
3. **Live 5-Hour & Weekly Quota Tracker Widgets**
   - Native Home Screen, Lock Screen, StandBy, CarPlay, Apple Watch complications, and Android widgets displaying Gemini & Claude 5h rolling and weekly balances with ticking reset timers;
   - Includes a 20-week token heatmap, cache hit-rate analytics, Quota Reset Vault, and one-tap multi-account switching.
4. **What's New in v1.4.0**
   - **In-Chat Scheduled Sends**: One-tap preset for *"Next 5h reset +1m"* with per-message model selection, attachment locking, and a 20-minute host-sleep grace guard;
   - **Share From Here (Live Guest Links)**: Long-press any message to share a time-limited link (`30m / 1h / 2h / 6h`) so teammates can watch or collaborate in a browser with zero login — protected by mobile approval gates by default and revocable anytime;
   - **Auto-Compact + PreInvocation Hook Rehydration**: Automatically compacts long conversations before hitting context ceilings or cache expiry (guarded by 10 safety gates) and re-injects goals, summaries, and active files via local hooks;
   - **Native Light Mode + 20-Language Localization**.
5. **Swarm, Workflows & Full-Duplex Voice**
   - Desktop-parity `/swarm` multi-agent board, `run_workflow` parallel sub-agent pipelines, live PTY terminal, and full-duplex voice calls (with hardware AEC on iOS).

---

## 3. Architecture & Security Positioning (Accuracy Checklist)

- ✅ **Accurate**:
  - **Local-first**: A lightweight Go gateway (`mgy`) runs on your own machine alongside Google Antigravity. Mobile devices connect over LAN, Tailscale, IPv6, or a **zero-knowledge end-to-end encrypted (E2EE) relay** (self-hostable);
  - **No Google password on your phone**;
  - **Independent & MIT open-source** — not affiliated with or endorsed by Google.
- ❌ **Please avoid**:
  - Do not describe Multigravity as a "reverse proxy", "API bypass", "crack", or an "official Google app".

---

## 4. 3-Step Quick Start (Copy-Paste for Video Descriptions)

1. **Install the gateway** on your Antigravity host:
   - macOS / Linux (Homebrew): `brew install GHSaiMo/tap/mgy`
   - macOS / Linux script: `curl -fsSL https://raw.githubusercontent.com/GHSaiMo/antigravity-mobile/main/scripts/install.sh | bash`
   - Windows PowerShell: see `https://multigravity.app/` or GitHub Releases
2. **Start `mgy`**: prints a single-use QR code (valid for 5 minutes).
3. **Scan with Multigravity** (App Store / Google Play) and start controlling your sessions.
