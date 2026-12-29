#!/usr/bin/env python3
"""
Reproducible generator for catalog.json in GHSaiMo/multigravity-media-kit.

Zero third-party dependencies (uses Python 3.9+ stdlib + scripts/verify-assets.py
helpers). Measures exact width, height, bytes, sha256, has_alpha, and
dirty_zero_alpha for every asset in the repository, plus Release bundle metadata.

Usage:
  python3 scripts/generate-catalog.py
  python3 scripts/generate-catalog.py --rigs-zip /tmp/mgy-rigs-stage/Multigravity-Blender-Rigs-v1.4.zip
"""

from __future__ import annotations

import argparse
import concurrent.futures
import importlib.util
import json
import mimetypes
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

REPO_SLUG = "GHSaiMo/multigravity-media-kit"
RELEASE_TAG = "v1.4.0"
BRANCH = "main"
RAW_BASE_URL = f"https://raw.githubusercontent.com/{REPO_SLUG}/{BRANCH}/"
RELEASE_LATEST_BASE = f"https://github.com/{REPO_SLUG}/releases/latest/download/"
RELEASE_TAG_BASE = f"https://github.com/{REPO_SLUG}/releases/download/{RELEASE_TAG}/"

ASSET_DIRS = (
    "01-brand",
    "02-ready-to-post",
    "03-blender-renders",
    "04-raw-screenshots",
    "07-ui-components",
    "06-creator-brief",
)

EXTRA_FILES = (
    "scripts/render_device.py",
)

TRANSPARENT_BRAND_EXACT = {
    "01-brand/avatar-circle-1024.png",
    "01-brand/app-icon-rounded-1024.png",
}

# Canonical Release B-roll metadata (verified from v1.4.0 GitHub Release)
BROLL_SPECS = [
    {
        "id": "release/broll-iphone-island-approval-zh",
        "name": "broll-iphone-island-approval-zh.mp4",
        "kind": "video-broll",
        "mime_type": "video/mp4",
        "width": 1206,
        "height": 2622,
        "duration_s": 26,
        "bytes": 4321691,
        "sha256": "e5ca7b5d456148890790452d356ca8cff59dd403e04da095f380cc4263f48c2e",
        "lang": "zh",
        "theme": "dark",
        "device": "iphone",
        "tags": ["video", "b-roll", "silent", "caption-free", "dynamic-island", "approval", "dark-mode", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): expanded Dynamic Island approval flow and live interaction.",
        "description_zh": "无字幕无 BGM iPhone 实机录屏（中文）：灵动岛展开审批流与实时交互。",
    },
    {
        "id": "release/broll-iphone-island-approval-en",
        "name": "broll-iphone-island-approval-en.mp4",
        "kind": "video-broll",
        "mime_type": "video/mp4",
        "width": 1206,
        "height": 2622,
        "duration_s": 25,
        "bytes": 4207673,
        "sha256": "33c6ec644de8544d4bf3e1db0d25eddf288b32ff0830dbe8afeaee0ce6cf7150",
        "lang": "en",
        "theme": "dark",
        "device": "iphone",
        "tags": ["video", "b-roll", "silent", "caption-free", "dynamic-island", "approval", "dark-mode", "iphone", "en"],
        "description": "Clean silent iPhone screen recording (EN): expanded Dynamic Island approval flow and live interaction.",
        "description_zh": "无字幕无 BGM iPhone 实机录屏（英文）：灵动岛展开审批流与实时交互。",
    },
    {
        "id": "release/broll-iphone-quota-tokens-zh",
        "name": "broll-iphone-quota-tokens-zh.mp4",
        "kind": "video-broll",
        "mime_type": "video/mp4",
        "width": 1206,
        "height": 2622,
        "duration_s": 16,
        "bytes": 2213171,
        "sha256": "c9ec47c787255f393716ec6ad5f5d9a9c2557758669006643164b4ea73e3ef97",
        "lang": "zh",
        "theme": "dark",
        "device": "iphone",
        "tags": ["video", "b-roll", "silent", "caption-free", "quota", "tokens", "token-heatmap", "model-picker", "dark-mode", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): 5h/7d quota view, 20-week token heatmap, and model selector.",
        "description_zh": "无字幕无 BGM iPhone 实机录屏（中文）：5h/7d 配额监控、20 周 Token 热力图与模型切换。",
    },
    {
        "id": "release/broll-iphone-swarm-plan-diff-zh",
        "name": "broll-iphone-swarm-plan-diff-zh.mp4",
        "kind": "video-broll",
        "mime_type": "video/mp4",
        "width": 1206,
        "height": 2622,
        "duration_s": 24,
        "bytes": 4212819,
        "sha256": "d5476de63633ebdbfd779e54629a7af710f5622f6c73708a7b13196663260460",
        "lang": "zh",
        "theme": "dark",
        "device": "iphone",
        "tags": ["video", "b-roll", "silent", "caption-free", "swarm", "multi-agent", "plan-review", "code-diff", "dark-mode", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): Swarm collaboration board, Plan review, and inline code diff.",
        "description_zh": "无字幕无 BGM iPhone 实机录屏（中文）：Swarm 多智能体协作看板、Plan 审批与代码 Diff 抽屉。",
    },
    {
        "id": "release/broll-ipad-split-workspace-zh",
        "name": "broll-ipad-split-workspace-zh.mp4",
        "kind": "video-broll",
        "mime_type": "video/mp4",
        "width": 1440,
        "height": 1920,
        "duration_s": 27,
        "bytes": 1627158,
        "sha256": "7dfffef63e428d6a82a1b3490b0d1b84465429c082627ea9d7cf6eaf8f18575b",
        "lang": "zh",
        "theme": "dark",
        "device": "ipad",
        "tags": ["video", "b-roll", "silent", "caption-free", "ipad", "split-view", "workspace", "dark-mode", "zh"],
        "description": "Clean silent iPad screen recording (ZH): dual-pane workspace navigation and large-screen layout.",
        "description_zh": "无字幕无 BGM iPad 实机录屏（中文）：双栏工作区浏览与大屏分屏交互。",
    },
]


# Exact semantic metadata for Ready-to-Post (12 images / lang, 3 thematic 4-image X sets)
READY_TO_POST_META: Dict[str, Tuple[List[str], str, str]] = {
    "01-lineup-4devices": (
        ["x-set-1", "hero", "flagship", "lineup", "4-devices", "macbook", "ipad", "iphone", "apple-watch"],
        "Ready-to-post 16:9 hero (Set 1 · Flagship Overview): 4-device continuity lineup across MacBook, iPad, iPhone, and Apple Watch.",
        "精选即发 16:9 封面图（套装 1 · 旗舰全家福与核心能力）：MacBook + iPad + iPhone + Apple Watch 四端协同全景。",
    ),
    "02-dynamic-island-approval": (
        ["x-set-1", "flagship", "dynamic-island", "approval", "home-widget", "quota", "5h-7d"],
        "Ready-to-post 16:9 visual (Set 1 · Flagship Overview): expanded Dynamic Island Allow/Deny approval pill and 4x4 live 5h/7d quota widget.",
        "精选即发 16:9 配图（套装 1 · 旗舰全家福与核心能力）：iPhone 灵动岛展开一键审批与桌面 4×4 实时 5h/7d 额度小组件。",
    ),
    "03-apple-watch-approval": (
        ["x-set-1", "flagship", "apple-watch", "approval", "high-risk", "keynote-negative-space"],
        "Ready-to-post 16:9 visual (Set 1 · Flagship Overview): Apple Watch 46mm wrist command approval with clean left negative space for headlines.",
        "精选即发 16:9 配图（套装 1 · 旗舰全家福与核心能力）：Apple Watch 46mm 抬腕终端审批特写（左侧留白便加标题）。",
    ),
    "04-light-mode-ipad-iphone": (
        ["x-set-1", "flagship", "v1.4.0", "porcelain", "ipad", "iphone", "plan-review"],
        "Ready-to-post 16:9 visual (Set 1 · Flagship Overview): Porcelain Light Studio iPad + iPhone duo showcasing native v1.4.0 Light Mode.",
        "精选即发 16:9 配图（套装 1 · 旗舰全家福与核心能力）：瓷白浅色棚拍 iPad + iPhone 双机原生 v1.4.0 浅色模式。",
    ),
    "05-quota-reset-vault": (
        ["x-set-3", "quota", "reset-vault", "5h-7d", "pro-workflow"],
        "Ready-to-post 16:9 visual (Set 3 · Multi-Agent & Pro Workflows): Dark titanium studio iPhone showing 5h/Weekly quotas and Banked Reset Vault.",
        "精选即发 16:9 配图（套装 3 · 多智能体与极客工作流）：暗调钛金棚拍 iPhone 5h/每周额度与重置保险库。",
    ),
    "06-scheduled-prompt-reset": (
        ["x-set-2", "v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "Ready-to-post 16:9 visual (Set 2 · v1.4.0 New Features): In-chat Scheduled Prompt sheet with one-tap 'Next 5h Reset +1m' preset and 20m sleep grace guard.",
        "精选即发 16:9 配图（套装 2 · v1.4.0 新特性实测）：会话内定时预约发送，一键「下次 5h 重置 +1m」卡点预设与 20 分钟休眠宽限。",
    ),
    "07-notification-center-filters": (
        ["x-set-2", "v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "Ready-to-post 16:9 visual (Set 2 · v1.4.0 New Features): Redesigned Notification Center with full-text search, Project/Host facets, and category chips.",
        "精选即发 16:9 配图（套装 2 · v1.4.0 新特性实测）：全新通知中心，支持全文搜索、多宿主机/项目筛选与分类芯片。",
    ),
    "08-model-picker-neon": (
        ["x-set-3", "v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator", "pro-workflow"],
        "Ready-to-post 16:9 visual (Set 3 · Multi-Agent & Pro Workflows): Dual-column Model Picker featuring Gemini 4 Neon effort tiers, Orchestrator, and Claude Opus 5.5.",
        "精选即发 16:9 配图（套装 3 · 多智能体与极客工作流）：双栏模型选择器，同屏切换 Gemini 4 Neon 推理档位、Orchestrator 与 Claude Opus 5.5。",
    ),
    "09-swarm-multi-agent": (
        ["x-set-3", "swarm", "multi-agent", "hive", "pro-workflow"],
        "Ready-to-post 16:9 visual (Set 3 · Multi-Agent & Pro Workflows): /swarm hexagonal pixel-bee hive topology visualizing live multi-agent collaboration.",
        "精选即发 16:9 配图（套装 3 · 多智能体与极客工作流）：/swarm 六边形像素蜂巢拓扑，实时监控多智能体协同。",
    ),
    "10-ipad-workflow-dark": (
        ["x-set-3", "v1.4.0", "workflow-subagents", "workflow", "multi-agent", "split-view", "pro-workflow"],
        "Ready-to-post 16:9 visual (Set 3 · Multi-Agent & Pro Workflows): iPad Pro 13-inch dual-pane parallel sub-agent workflow pipeline in Dark Mode.",
        "精选即发 16:9 配图（套装 3 · 多智能体与极客工作流）：iPad Pro 13 英寸深色双栏并行子代理（run_workflow）流水线。",
    ),
    "11-light-scheduled-prompt": (
        ["x-set-2", "v1.4.0", "scheduled-prompts", "quota-reset-1m", "porcelain"],
        "Ready-to-post 16:9 visual (Set 2 · v1.4.0 New Features): Porcelain Light Studio iPhone showcasing Light Mode Scheduled Prompt ('Next 5h Reset +1m').",
        "精选即发 16:9 配图（套装 2 · v1.4.0 新特性实测）：瓷白浅色棚拍 iPhone 浅色模式定时预约发送（下次 5h 重置 +1m）。",
    ),
    "12-light-quota-vault": (
        ["x-set-2", "v1.4.0", "quota", "reset-vault", "5h-7d", "porcelain"],
        "Ready-to-post 16:9 visual (Set 2 · v1.4.0 New Features): Porcelain Light Studio iPhone showcasing Light Mode 5h/Weekly Quotas & Banked Reset Vault.",
        "精选即发 16:9 配图（套装 2 · v1.4.0 新特性实测）：瓷白浅色棚拍 iPhone 浅色模式 5h/每周额度与重置保险库。",
    ),
}


# Exact semantic metadata for Blender 3D Renders (studio-dark 10, studio-light 6, transparent 10 per lang)
BLENDER_RENDER_META: Dict[str, Tuple[List[str], str, str]] = {
    "lineup-4devices-dark": (
        ["lineup", "4-devices", "macbook", "ipad", "iphone", "apple-watch", "hero"],
        "Obsidian dark studio 3D render: 4-device continuity lineup (MacBook + iPad + iPhone + Apple Watch).",
        "暗调钛金棚拍 3D 渲染：MacBook + iPad + iPhone + Apple Watch 四端全家福。",
    ),
    "iphone-island-dark": (
        ["dynamic-island", "approval", "home-widget", "quota"],
        "Obsidian dark studio 3D render: iPhone showing expanded Dynamic Island approval pill and 4x4 live quota widget.",
        "暗调钛金棚拍 3D 渲染：iPhone 灵动岛展开审批与桌面 4×4 实时额度小组件。",
    ),
    "iphone-quota-dark": (
        ["quota", "reset-vault", "5h-7d"],
        "Obsidian dark studio 3D render: iPhone showing 5h/Weekly rolling quotas and Banked Reset Vault.",
        "暗调钛金棚拍 3D 渲染：iPhone 5h/每周滚动配额与重置保险库。",
    ),
    "watch-approval-dark": (
        ["apple-watch", "approval", "high-risk", "keynote-negative-space"],
        "Obsidian dark studio 3D render: Apple Watch 46mm wrist command approval with left negative space for Keynote titles.",
        "暗调钛金棚拍 3D 渲染：Apple Watch 46mm 抬腕终端审批（左侧 Keynote 留白）。",
    ),
    "iphone-scheduled-dark": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "Obsidian dark studio 3D render: iPhone showing v1.4.0 Scheduled Prompt sheet with 'Next 5h Reset +1m' preset.",
        "暗调钛金棚拍 3D 渲染：iPhone v1.4.0 会话内定时预约发送（「下次 5h 重置 +1m」预设）。",
    ),
    "iphone-notifications-dark": (
        ["v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "Obsidian dark studio 3D render: iPhone showing v1.4.0 Notification Center with search bar, host facets, and category chips.",
        "暗调钛金棚拍 3D 渲染：iPhone v1.4.0 通知中心（全文搜索、多宿主机筛选与分类芯片）。",
    ),
    "iphone-models-dark": (
        ["v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator"],
        "Obsidian dark studio 3D render: iPhone showing dual-column Gemini 4 Neon / Orchestrator / Claude Opus 5.5 Model Picker.",
        "暗调钛金棚拍 3D 渲染：iPhone 双栏模型选择器（Gemini 4 Neon 推理档位 / Orchestrator / Claude Opus 5.5）。",
    ),
    "iphone-swarm-dark": (
        ["swarm", "multi-agent", "hive"],
        "Obsidian dark studio 3D render: iPhone showing hexagonal pixel-bee /swarm multi-agent topology.",
        "暗调钛金棚拍 3D 渲染：iPhone /swarm 六边形像素蜂巢多智能体协同拓扑。",
    ),
    "iphone-context-dark": (
        ["v1.4.0", "context-breakdown", "ttft-tps", "auto-compact"],
        "Obsidian dark studio 3D render: iPhone showing Live Context Breakdown sheet (TPS, TTFT, One-Tap Compact, Top-3 consumers).",
        "暗调钛金棚拍 3D 渲染：iPhone 实时上下文占用剖析（TPS/TTFT、一键压缩与 Top-3 消耗步骤）。",
    ),
    "ipad-workflow-dark": (
        ["v1.4.0", "workflow-subagents", "workflow", "multi-agent", "split-view"],
        "Obsidian dark studio 3D render: iPad Pro 13-inch dual-pane parallel sub-agents (run_workflow) pipeline.",
        "暗调钛金棚拍 3D 渲染：iPad Pro 13 英寸双栏并行子代理（run_workflow）流水线。",
    ),
    "ipad-iphone-light": (
        ["v1.4.0", "ipad", "iphone", "plan-review"],
        "Porcelain light studio 3D render: iPad + iPhone duo in crisp native v1.4.0 Light Mode.",
        "瓷白浅色棚拍 3D 渲染：iPad + iPhone 双机原生 v1.4.0 浅色模式。",
    ),
    "iphone-home-light": (
        ["v1.4.0", "home-screen"],
        "Porcelain light studio 3D render: solo iPhone showing native v1.4.0 Light Mode Home workspace.",
        "瓷白浅色棚拍 3D 渲染：iPhone 单机原生 v1.4.0 浅色模式首页工作台。",
    ),
    "iphone-scheduled-light": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "Porcelain light studio 3D render: iPhone showing crisp Light Mode Scheduled Prompt ('Next 5h Reset +1m').",
        "瓷白浅色棚拍 3D 渲染：iPhone 浅色模式定时预约发送（「下次 5h 重置 +1m」）。",
    ),
    "iphone-quota-light": (
        ["v1.4.0", "quota", "reset-vault", "5h-7d"],
        "Porcelain light studio 3D render: iPhone showing crisp Light Mode 5h/Weekly Quotas & Banked Reset Vault.",
        "瓷白浅色棚拍 3D 渲染：iPhone 浅色模式 5h/每周额度与重置保险库。",
    ),
    "iphone-notifications-light": (
        ["v1.4.0", "notification-center", "filters", "search"],
        "Porcelain light studio 3D render: iPhone showing crisp Light Mode Notification Center with search & filter chips.",
        "瓷白浅色棚拍 3D 渲染：iPhone 浅色模式通知中心（搜索栏与分类筛选芯片）。",
    ),
    "iphone-font-slider-light": (
        ["v1.4.0", "font-slider", "typography", "settings"],
        "Porcelain light studio 3D render: iPhone showing Light Mode 9-tier Text Size slider (110%) with live chat bubble preview.",
        "瓷白浅色棚拍 3D 渲染：iPhone 浅色模式 9 档字号精细调节滑块（110%）与实时聊天气泡预览。",
    ),
    "lineup-4devices-alpha": (
        ["lineup", "4-devices", "macbook", "ipad", "iphone", "apple-watch", "hero"],
        "Tight-cropped transparent Alpha 3D cutout (32px safety pad, zero halo): 4-device continuity lineup.",
        "紧裁纯透明底 Alpha 3D 元件（32px 安全留白、零光晕污点）：四端协同全家福。",
    ),
    "iphone-island-alpha": (
        ["dynamic-island", "approval", "home-widget", "quota"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone Dynamic Island approval & live quota widget.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone 灵动岛展开审批与桌面小组件。",
    ),
    "watch-approval-alpha": (
        ["apple-watch", "approval", "high-risk", "full-band"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): Apple Watch 46mm full unclipped band command approval.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：Apple Watch 46mm 完整表带抬腕审批。",
    ),
    "iphone-home-light-alpha": (
        ["v1.4.0", "home-screen"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone in native v1.4.0 Light Mode.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone 原生 v1.4.0 浅色模式首页。",
    ),
    "ipad-plan-light-alpha": (
        ["v1.4.0", "plan-review", "mermaid"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPad in native v1.4.0 Light Mode Plan review.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPad 原生 v1.4.0 浅色模式 Plan 计划审批。",
    ),
    "iphone-scheduled-alpha": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone v1.4.0 Scheduled Prompt ('Next 5h Reset +1m').",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone v1.4.0 定时预约发送（「下次 5h 重置 +1m」）。",
    ),
    "iphone-notifications-alpha": (
        ["v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone v1.4.0 Notification Center with search & filter chips.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone v1.4.0 通知中心（搜索与多维筛选芯片）。",
    ),
    "iphone-models-alpha": (
        ["v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone dual-column Gemini 4 Neon / Opus 5.5 Model Picker.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone 双栏模型选择器（Gemini 4 Neon / Opus 5.5）。",
    ),
    "iphone-quota-alpha": (
        ["quota", "reset-vault", "5h-7d"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPhone 5h/Weekly Quotas & Banked Reset Vault.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPhone 5h/每周额度与重置保险库。",
    ),
    "ipad-workflow-dark-alpha": (
        ["v1.4.0", "workflow-subagents", "workflow", "multi-agent", "split-view"],
        "Tight-cropped transparent Alpha 3D cutout (32px pad): iPad Pro 13-inch dual-pane parallel sub-agents workflow.",
        "紧裁纯透明底 Alpha 3D 元件（32px 留白）：iPad Pro 13 英寸深色双栏并行子代理流水线。",
    ),
}


# Exact semantic metadata for Atomic Transparent UI Components (14 / lang = 28 total)
UI_COMPONENT_META: Dict[str, Tuple[List[str], str, str]] = {
    "dynamic-island-approval": (
        ["dynamic-island", "approval", "live-activity"],
        "Atomic transparent cutout: expanded Dynamic Island Allow/Deny command approval pill.",
        "独立圆角透明贴片：灵动岛展开 Allow/Deny 审批胶囊。",
    ),
    "lockscreen-live-activity": (
        ["lock-screen", "live-activity", "approval"],
        "Atomic transparent cutout: iOS Lock Screen interactive Live Activity approval card.",
        "独立圆角透明贴片：iOS 锁屏 Live Activity 实时审批卡片。",
    ),
    "home-widget-4x4": (
        ["home-widget", "quota", "5h-7d"],
        "Atomic transparent cutout: 4x4 iOS Home Screen live 5h/7d quota & active chats widget.",
        "独立圆角透明贴片：iOS 桌面 4×4 实时 5h/7d 额度与活跃会话小组件。",
    ),
    "quota-reset-vault": (
        ["quota", "reset-vault", "5h-7d"],
        "Atomic transparent cutout: 5h/Weekly Quota & Banked Reset Vault card.",
        "独立圆角透明贴片：5h/每周额度与重置保险库卡片。",
    ),
    "watch-approval-card": (
        ["apple-watch", "approval", "high-risk"],
        "Atomic transparent cutout: rounded 416x496 Apple Watch command approval card.",
        "独立圆角透明贴片：416×496 Apple Watch 抬腕命令审批界面。",
    ),
    "watch-complications": (
        ["apple-watch", "watchface-complications", "quota"],
        "Atomic transparent cutout: rounded 416x496 Apple Watch watchface quota complications.",
        "独立圆角透明贴片：416×496 Apple Watch 表盘实时额度复杂功能。",
    ),
    "scheduled-prompt-sheet": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "Atomic transparent cutout: v1.4.0 Scheduled Prompt sheet with 'Next 5h Reset +1m' preset, custom time & 20m sleep grace guard.",
        "独立圆角透明贴片：v1.4.0 会话内定时预约发送面板（「下次 5h 重置 +1m」卡点预设、自定义时间与 20 分钟休眠宽限）。",
    ),
    "scheduled-queue-card": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m", "queue-card"],
        "Atomic transparent cutout: v1.4.0 in-chat expanded Scheduled Prompt queue card with live countdowns & model badges.",
        "独立圆角透明贴片：v1.4.0 对话内待发送定时预约队列卡片（含重置倒计时与模型徽章）。",
    ),
    "share-from-here-card": (
        ["v1.4.0", "guest-share", "share-from-here", "approval-gate"],
        "Atomic transparent cutout: v1.4.0 floating 'Share Chat from Here' guest-share modal with 30m/1h/2h/6h expiry & approval gate.",
        "独立圆角透明贴片：v1.4.0「从此处分享对话」外链协作弹窗（30m/1h/2h/6h 有效期与默认审批门禁）。",
    ),
    "notification-filter-panel": (
        ["v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "Atomic transparent cutout: v1.4.0 Notification Center panel with search bar, host/project facets, filter chips & 6 alert rows.",
        "独立圆角透明贴片：v1.4.0 全新通知中心面板（搜索栏、项目/宿主机筛选、分类芯片与 6 条实时通知）。",
    ),
    "model-picker-sheet": (
        ["v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator"],
        "Atomic transparent cutout: v1.4.0 dual-column Model Picker (Model list + Effort tier popover with clean transparent gap).",
        "独立圆角透明贴片：v1.4.0 双栏模型选择器悬浮卡（左侧模型列表 + 右侧推理强度栏，中间纯透明零背景溢出）。",
    ),
    "context-breakdown-card": (
        ["v1.4.0", "context-breakdown", "ttft-tps", "auto-compact"],
        "Atomic transparent cutout: v1.4.0 Live Context Breakdown sheet (progress bar, 134.8 t/s TPS, 5.40s TTFT, Compact CTA & Top-3 consumers).",
        "独立圆角透明贴片：v1.4.0 实时上下文剖析面板（进度条、134.8 t/s TPS、5.40s TTFT、一键压缩与 Top-3 消耗项）。",
    ),
    "font-slider-preview": (
        ["v1.4.0", "font-slider", "typography", "settings"],
        "Atomic transparent cutout: v1.4.0 9-tier Text Size slider (110% fine steps) with live Markdown/Swift chat bubble preview.",
        "独立圆角透明贴片：v1.4.0 9 档字号精细滑块（110%）与实时 Markdown/Swift 聊天气泡预览。",
    ),
    "ai-install-prompt-card": (
        ["v1.4.0", "onboarding-ai-install", "onboarding", "install"],
        "Atomic transparent cutout: v1.4.0 'Ask Desktop AI to Install [Recommended]' copyable onboarding prompt card.",
        "独立圆角透明贴片：v1.4.0「发给电脑 AI 一键安装网关 [推荐]」引导复制卡片。",
    ),
}


# Exact semantic metadata for Raw Screenshots (keyed by "<subcat>/<stem>")
RAW_SCREENSHOT_META: Dict[str, Tuple[List[str], str, str]] = {
    # iphone-dark (26)
    "iphone-dark/01-home": (
        ["home-screen", "sessions"],
        "Home sessions list and multi-workspace overview in Dark Mode.",
        "深色模式首页会话列表与多工作区总览。",
    ),
    "iphone-dark/02-widget-homescreen": (
        ["home-widget", "quota", "5h-7d"],
        "iOS Home Screen 4x4 live 5h/7d quota and active sessions widget.",
        "iOS 桌面 4×4 实时 5h/7d 额度与活跃会话小组件。",
    ),
    "iphone-dark/02b-dynamic-island-approval": (
        ["dynamic-island", "approval", "live-activity"],
        "Expanded Dynamic Island Allow/Deny command approval pill over Home Screen.",
        "灵动岛长按展开 Allow/Deny 终端命令审批实拍。",
    ),
    "iphone-dark/02c-lockscreen-live-activity": (
        ["lock-screen", "live-activity", "approval"],
        "iOS Lock Screen interactive Live Activity command approval banner.",
        "iOS 锁屏 Live Activity 实时交互审批卡片。",
    ),
    "iphone-dark/03-quota-vault": (
        ["quota", "reset-vault", "5h-7d"],
        "Live 5h/Weekly rolling quotas, pace ticks, and Banked Reset Vault.",
        "5h 滚动与每周实时额度、消耗节奏刻度及重置保险库。",
    ),
    "iphone-dark/04-token-history": (
        ["token-heatmap", "token-history", "quota"],
        "20-week token usage heatmap and prompt cache hit-rate analytics.",
        "20 周 Token 消耗热力图与提示词缓存命中率统计。",
    ),
    "iphone-dark/05-command-approval": (
        ["approval", "high-risk"],
        "In-chat high-risk terminal command approval card with Allow/Deny controls.",
        "对话内高危终端命令审批卡片（支持一键允许/拒绝）。",
    ),
    "iphone-dark/06-swarm-hive": (
        ["swarm", "multi-agent", "hive"],
        "/swarm hexagonal pixel-bee hive topology for live multi-agent orchestration.",
        "/swarm 六边形像素蜂巢拓扑，可视化多智能体实时协同。",
    ),
    "iphone-dark/07-plan-mermaid": (
        ["plan-review", "mermaid"],
        "Implementation Plan review with offline Mermaid diagram and one-tap Proceed.",
        "Implementation Plan 实施方案评审，支持离线 Mermaid 流程图与一键 Proceed。",
    ),
    "iphone-dark/08-changes-diff": (
        ["code-diff", "git-diff"],
        "Inline syntax-highlighted Git code changes diff drawer.",
        "行内语法高亮 Git 代码变更 Diff 抽屉。",
    ),
    "iphone-dark/09-voice-call": (
        ["voice", "aec"],
        "Full-duplex voice call mode with hardware echo cancellation (AEC).",
        "全双工语音对话模式（支持 iOS 硬件级回声消除 AEC）。",
    ),
    "iphone-dark/10-share-card": (
        ["share-card"],
        "Clean long-image conversation export and share card.",
        "对话长图导出与排版分享卡片。",
    ),
    "iphone-dark/11-scheduled-prompt-picker": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "v1.4.0 Scheduled Prompt sheet with 'Next 5h Reset +1m' preset, model badge, custom date/time, and 20m sleep grace hint.",
        "v1.4.0 会话内定时预约发送面板（「下次 5h 重置 +1m」卡点预设、独立选模型与 20 分钟休眠宽限提示）。",
    ),
    "iphone-dark/12-scheduled-queue-card": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m", "queue-card"],
        "v1.4.0 in-chat expanded Scheduled Prompt queue card showing pending prompts, countdowns, and model badges.",
        "v1.4.0 对话内待发送定时预约队列卡片（展示 5h 重置 / 次日 09:00 倒计时与模型徽章）。",
    ),
    "iphone-dark/13-share-from-here": (
        ["v1.4.0", "guest-share", "share-from-here", "approval-gate"],
        "v1.4.0 floating 'Share Chat from Here' guest-share modal with 30m/1h/2h/6h expiry chips and default Request Review approval gate.",
        "v1.4.0「从此处分享对话」限时外链协作弹窗（30m/1h/2h/6h 有效期芯片、前文安全提醒与默认审批门禁）。",
    ),
    "iphone-dark/14-notification-center": (
        ["v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "v1.4.0 redesigned Notification Center with search bar, Project/Host facet filter, category chips, and 6 multi-host rows.",
        "v1.4.0 全新通知中心（全文搜索、项目/宿主机筛选、分类芯片与 6 条多机通知流）。",
    ),
    "iphone-dark/15-home-pinned-sort": (
        ["v1.4.0", "pinned-sort", "home-screen", "sessions"],
        "v1.4.0 Home list featuring top Pinned section and 3-state Sort By workbench toolbar (Last Updated / Last Prompt / Manual Order).",
        "v1.4.0 首页会话置顶分区与三态排序工作台栏（最近更新 / 最近提问 / 手动排序）。",
    ),
    "iphone-dark/16-model-picker": (
        ["v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator"],
        "v1.4.0 dual-column Model Picker (Gemini 4 Neon Low/Med/High/XHigh, Carbon/Argon/Hydrogen, Orchestrator, Claude Opus/Sonnet 5.5).",
        "v1.4.0 双栏模型选择器（Gemini 4 Neon 4 档推理强度、Carbon/Hydrogen、Orchestrator 与 Claude Opus/Sonnet 5.5）。",
    ),
    "iphone-dark/17-launchpad-slash": (
        ["v1.4.0", "launchpad", "slash-commands"],
        "v1.4.0 New Chat Launchpad with customizable 2x2 shortcuts, Slash Commands grid, and workspace prompt ideas.",
        "v1.4.0 新对话启动台（Launchpad），含 2×2 自定义快捷入口、斜杠命令与工作区 Prompt 建议。",
    ),
    "iphone-dark/18-workflow-subagents": (
        ["v1.4.0", "workflow-subagents", "workflow", "multi-agent"],
        "v1.4.0 multi-agent run_workflow parallel sub-agents pipeline grid with live model badges.",
        "v1.4.0 多智能体 run_workflow 并行子代理流水线网格与实时模型徽章。",
    ),
    "iphone-dark/19-context-breakdown": (
        ["v1.4.0", "context-breakdown", "ttft-tps", "auto-compact"],
        "v1.4.0 Live Context Breakdown sheet with progress bar, 134.8 t/s TPS, 5.40s TTFT, warm cache flame pill, One-Tap Compact, and Top-3 consumers.",
        "v1.4.0 实时上下文占用剖析（进度条、134.8 t/s TPS、5.40s TTFT、热缓存胶囊、一键压缩与 Top-3 消耗项）。",
    ),
    "iphone-dark/20-settings-alerts-compact": (
        ["v1.4.0", "notification-center", "auto-compact", "push-notification", "settings"],
        "v1.4.0 split Push Notification toggles (Approvals/Completed/Failed/Stalled), Auto-Compact shortcut, and Quota Alerts settings.",
        "v1.4.0 独立推送开关拆分（审批/完成/失败/卡顿）、自动防失忆压缩快捷入口与额度预警设置。",
    ),
    "iphone-dark/21-settings-font-slider": (
        ["v1.4.0", "font-slider", "typography", "settings"],
        "v1.4.0 9-tier Text Size slider (110% fine steps) with live User + Agent Markdown/Swift preview bubbles.",
        "v1.4.0 9 档字号精细滑块（110% 档位，正文/代码字号联动）与实时聊天气泡预览。",
    ),
    "iphone-dark/22-gesture-tips-guide": (
        ["v1.4.0", "gesture-guide", "shortcuts"],
        "v1.4.0 built-in offline 8-tip Gestures & Shortcuts interactive guide.",
        "v1.4.0 内置离线 8 条交互手势与快捷操作指南。",
    ),
    "iphone-dark/23-automations-tasks": (
        ["v1.4.0", "automations", "cron", "background-tasks"],
        "v1.4.0 Automations & Global Background Tasks / Cron jobs board.",
        "v1.4.0 自动化 Cron 定时任务与全局后台任务看板。",
    ),
    "iphone-dark/24-onboarding-ai-install": (
        ["v1.4.0", "onboarding-ai-install", "onboarding", "install"],
        "v1.4.0 Onboarding screen featuring standalone 'Ask Desktop AI to Install [Recommended]' copyable prompt card plus QR & Demo CTAs.",
        "v1.4.0 新手引导页，内置「发给电脑 AI 一键安装网关 [推荐]」复制卡片与扫码/离线体验入口。",
    ),
    # iphone-light (10)
    "iphone-light/01-home-light": (
        ["v1.4.0", "home-screen", "sessions"],
        "Native v1.4.0 Light Mode Home sessions list.",
        "原生 v1.4.0 浅色模式首页会话列表。",
    ),
    "iphone-light/02-plan-light": (
        ["v1.4.0", "plan-review", "mermaid"],
        "Native v1.4.0 Light Mode Implementation Plan with offline Mermaid diagram.",
        "原生 v1.4.0 浅色模式 Plan 实施方案与 Mermaid 流程图。",
    ),
    "iphone-light/03-report-light": (
        ["v1.4.0", "report"],
        "Native v1.4.0 Light Mode session summary and merge report.",
        "原生 v1.4.0 浅色模式会话总结与合并报告。",
    ),
    "iphone-light/04-quota-vault-light": (
        ["v1.4.0", "quota", "reset-vault", "5h-7d"],
        "v1.4.0 Light Mode 5h/Weekly Quotas & Banked Reset Vault.",
        "v1.4.0 浅色模式 5h/每周实时额度与重置保险库。",
    ),
    "iphone-light/05-scheduled-prompt-light": (
        ["v1.4.0", "scheduled-prompts", "quota-reset-1m"],
        "v1.4.0 Light Mode Scheduled Prompt sheet with 'Next 5h Reset +1m' preset and 20m sleep grace policy.",
        "v1.4.0 浅色模式定时预约发送面板（「下次 5h 重置 +1m」与 20 分钟休眠宽限）。",
    ),
    "iphone-light/06-notification-center-light": (
        ["v1.4.0", "notification-center", "filters", "search", "multi-host"],
        "v1.4.0 Light Mode Notification Center with search bar, filter chips, and 6 alert rows.",
        "v1.4.0 浅色模式全新通知中心（搜索、筛选芯片与 6 条通知）。",
    ),
    "iphone-light/07-model-picker-light": (
        ["v1.4.0", "model-picker", "gemini-4-neon", "claude-opus-5.5", "orchestrator"],
        "v1.4.0 Light Mode dual-column Model Picker.",
        "v1.4.0 浅色模式双栏模型选择器。",
    ),
    "iphone-light/08-swarm-hive-light": (
        ["v1.4.0", "swarm", "multi-agent", "hive"],
        "v1.4.0 Light Mode Swarm Hive hexagonal pixel-bee topology on warm ivory (#FAF8F1) canvas.",
        "v1.4.0 浅色模式 Swarm 像素蜂巢拓扑（暖象牙白 #FAF8F1 主题）。",
    ),
    "iphone-light/09-settings-font-slider-light": (
        ["v1.4.0", "font-slider", "typography", "settings"],
        "v1.4.0 Light Mode 9-tier Text Size slider (110%) with live chat bubble preview.",
        "v1.4.0 浅色模式 9 档字号精细滑块（110%）与实时气泡预览。",
    ),
    "iphone-light/10-onboarding-ai-install-light": (
        ["v1.4.0", "onboarding-ai-install", "onboarding", "install"],
        "v1.4.0 Light Mode Onboarding screen with 'Ask Desktop AI to Install [Recommended]' card.",
        "v1.4.0 浅色模式新手引导页（「发给电脑 AI 一键安装网关 [推荐]」）。",
    ),
    # ipad (6)
    "ipad/01-plan-dark": (
        ["plan-review", "mermaid", "split-view"],
        "iPad Pro dual-pane Dark Mode Implementation Plan review.",
        "iPad Pro 深色双栏 Plan 实施方案评审。",
    ),
    "ipad/02-plan-light": (
        ["v1.4.0", "plan-review", "mermaid", "split-view"],
        "iPad Pro dual-pane Light Mode Implementation Plan review.",
        "iPad Pro 浅色双栏 Plan 实施方案评审。",
    ),
    "ipad/03-report-light": (
        ["v1.4.0", "report", "split-view"],
        "iPad Pro dual-pane Light Mode session merge report.",
        "iPad Pro 浅色双栏会话合并报告。",
    ),
    "ipad/04-workflow-dark": (
        ["v1.4.0", "workflow-subagents", "workflow", "multi-agent", "split-view"],
        "iPad Pro 13-inch M5 Dark Mode dual-pane parallel sub-agents (run_workflow) workspace.",
        "iPad Pro 13 英寸 M5 深色双栏并行子代理（run_workflow）工作区。",
    ),
    "ipad/05-swarm-dark": (
        ["v1.4.0", "swarm", "multi-agent", "hive", "split-view"],
        "iPad Pro 13-inch M5 Dark Mode dual-pane Swarm Hive topology overlay.",
        "iPad Pro 13 英寸 M5 深色双栏 Swarm 蜂巢拓扑浮层。",
    ),
    "ipad/06-quota-light": (
        ["v1.4.0", "quota", "reset-vault", "5h-7d", "split-view"],
        "iPad Pro 13-inch M5 Light Mode dual-pane workspace with Quota & Banked Reset Vault overlay.",
        "iPad Pro 13 英寸 M5 浅色双栏工作区与额度/重置保险库浮层。",
    ),
    # duo (2)
    "duo/01-workflow-dark": (
        ["workflow-subagents", "workflow", "multi-agent", "split-view"],
        "iPhone Duo unfolded dual-pane parallel sub-agent workflow in Dark Mode.",
        "iPhone Duo 折叠屏展开双栏并行子代理工作流（深色模式）。",
    ),
    "duo/02-workflow-light": (
        ["v1.4.0", "workflow-subagents", "workflow", "multi-agent", "split-view"],
        "iPhone Duo unfolded dual-pane parallel sub-agent workflow in Light Mode.",
        "iPhone Duo 折叠屏展开双栏并行子代理工作流（浅色模式）。",
    ),
    # watch (6)
    "watch/01-home-sessions": (
        ["sessions", "home-screen"],
        "Apple Watch active sessions list.",
        "Apple Watch 活跃会话列表。",
    ),
    "watch/02-approval-standard": (
        ["approval", "standard"],
        "Apple Watch standard command approval card.",
        "Apple Watch 标准命令抬腕审批。",
    ),
    "watch/03-approval-highrisk": (
        ["approval", "high-risk"],
        "Apple Watch high-risk terminal command approval card.",
        "Apple Watch 高危终端命令抬腕审批。",
    ),
    "watch/04-voice-prompt": (
        ["voice"],
        "Apple Watch wrist voice prompt reply screen.",
        "Apple Watch 抬腕语音快捷回复。",
    ),
    "watch/05-quota-gateway": (
        ["quota", "gateway", "5h-7d"],
        "Apple Watch live 5h/7d quota & local gateway status monitor.",
        "Apple Watch 实时 5h/7d 额度与网关状态监控。",
    ),
    "watch/06-watchface-complications": (
        ["watchface-complications", "quota"],
        "Apple Watch watchface real-time quota complications.",
        "Apple Watch 表盘实时额度复杂功能。",
    ),
    # android (4)
    "android/01-home-dark": (
        ["home-screen", "sessions"],
        "Android native Dark Mode home sessions list.",
        "Android 原生深色模式首页会话列表。",
    ),
    "android/02-home-light": (
        ["v1.4.0", "home-screen", "sessions"],
        "Android native Light Mode home sessions list.",
        "Android 原生浅色模式首页会话列表。",
    ),
    "android/03-approval-dark": (
        ["approval", "high-risk"],
        "Android native Dark Mode command approval card.",
        "Android 原生深色模式命令审批卡片。",
    ),
    "android/04-push-dark": (
        ["push-notification", "notification-center"],
        "Android native FCM push notification banner preview.",
        "Android 原生 FCM 推送通知横幅实拍。",
    ),
}


_VERIFIER_MOD = None


def _load_verifier_module(script_dir: Path):
    global _VERIFIER_MOD
    if _VERIFIER_MOD is not None:
        return _VERIFIER_MOD
    spec = importlib.util.spec_from_file_location(
        "verify_assets", str(script_dir / "verify-assets.py")
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules["verify_assets"] = mod
    spec.loader.exec_module(mod)
    _VERIFIER_MOD = mod
    return mod


def _audit_png_worker(path_str: str) -> Dict[str, Any]:
    mod = _load_verifier_module(Path(__file__).resolve().parent)
    res = mod.audit_png_rgba(path_str)
    return {
        "is_rgba": res.is_rgba,
        "error": res.error,
        "dirty_zero_alpha": res.dirty_zero_alpha,
        "bbox": list(res.bbox) if res.bbox is not None else None,
    }


def _is_transparent_png_rel(rel: str) -> bool:
    if not rel.lower().endswith(".png"):
        return False
    if rel.startswith("03-blender-renders/transparent/"):
        return True
    if rel.startswith("07-ui-components/"):
        return True
    if rel in TRANSPARENT_BRAND_EXACT:
        return True
    if rel.startswith("01-brand/logo-") and rel.endswith("-1024.png"):
        return True
    return False


def _mime_for(path: Path) -> str:
    ext = path.suffix.lower()
    mapping = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".svg": "image/svg+xml",
        ".webp": "image/webp",
        ".md": "text/markdown",
        ".json": "application/json",
        ".py": "text/x-python",
        ".mp4": "video/mp4",
        ".zip": "application/zip",
    }
    return mapping.get(ext) or (mimetypes.guess_type(path.name)[0] or "application/octet-stream")


def _extract_feature_tags(stem: str) -> List[str]:
    low = stem.lower()
    candidates = [
        ("lineup", "lineup"),
        ("4devices", "4-devices"),
        ("island", "dynamic-island"),
        ("approval", "approval"),
        ("highrisk", "high-risk"),
        ("standard", "standard"),
        ("quota", "quota"),
        ("vault", "reset-vault"),
        ("token", "token-heatmap"),
        ("history", "token-history"),
        ("widget", "home-widget"),
        ("lockscreen", "lock-screen"),
        ("live-activity", "live-activity"),
        ("scheduled", "scheduled-prompts"),
        ("share-from-here", "guest-share"),
        ("notification", "notification-center"),
        ("pinned", "pinned-sort"),
        ("model-picker", "model-picker"),
        ("models", "model-picker"),
        ("launchpad", "launchpad"),
        ("subagents", "workflow-subagents"),
        ("context", "context-breakdown"),
        ("font-slider", "font-slider"),
        ("gesture", "gesture-guide"),
        ("automations", "automations"),
        ("ai-install", "onboarding-ai-install"),
        ("onboarding", "onboarding"),
        ("compact", "auto-compact"),
        ("swarm", "swarm"),
        ("hive", "multi-agent"),
        ("plan", "plan-review"),
        ("mermaid", "mermaid"),
        ("diff", "code-diff"),
        ("changes", "git-diff"),
        ("voice", "voice"),
        ("share-card", "share-card"),
        ("report", "report"),
        ("workflow", "workflow"),
        ("complications", "watchface-complications"),
        ("gateway", "gateway"),
        ("sessions", "sessions"),
        ("push", "push-notification"),
        ("home", "home-screen"),
        ("light", "light-mode"),
        ("dark", "dark-mode"),
        ("alpha", "alpha"),
        ("ipad", "ipad"),
        ("iphone", "iphone"),
        ("watch", "apple-watch"),
        ("duo", "foldable"),
        ("android", "android"),
    ]
    tags: List[str] = []
    for needle, tag in candidates:
        if needle in low and tag not in tags:
            tags.append(tag)
    return tags


def _theme_mode_tags(theme: str) -> List[str]:
    if theme == "dark":
        return ["dark", "dark-mode"]
    if theme == "light":
        return ["light", "light-mode"]
    return []


def _classify_asset(rel: str) -> Tuple[str, str, Optional[str], str, str, str, List[str], str, str]:
    """Return (id, category, subcategory, lang, theme, device, tags, description, description_zh)."""
    p = Path(rel)
    parts = p.parts
    top = parts[0]
    stem = p.stem
    ext = p.suffix.lower()

    if top == "01-brand":
        asset_id = f"brand/{stem}" + (f"-{ext.lstrip('.')}" if ext == ".svg" else "")
        lang = "neutral"
        device = "brand"
        theme = "neutral"
        tags = ["brand"]
        if stem == "brand-colors":
            tags.extend(["palette", "colors", "zero-magenta", "guidelines"])
            desc = "Official Apple HIG color palette (Hex) and Zero-Magenta visual guidelines."
            desc_zh = "官方 Apple HIG 调色板（Hex 色值）与零洋红视觉规范。"
        elif "logo-mono-dark" in stem:
            theme = "light"
            tags.extend(["logo", "monochrome", "dark-ink", "for-light-bg", "light-mode", ext.lstrip(".")])
            desc = f"Monochrome dark Multigravity logo for light backgrounds ({ext.lstrip('.').upper()})."
            desc_zh = f"深色单色 Multigravity Logo，适用于浅色背景（{ext.lstrip('.').upper()}）。"
        elif "logo-mono-light" in stem:
            theme = "dark"
            tags.extend(["logo", "monochrome", "white", "for-dark-bg", "dark-mode", ext.lstrip(".")])
            desc = f"Monochrome white Multigravity logo for dark backgrounds ({ext.lstrip('.').upper()})."
            desc_zh = f"纯白单色 Multigravity Logo，适用于深色背景（{ext.lstrip('.').upper()}）。"
        elif "logo-color" in stem:
            tags.extend(["logo", "color", "primary", ext.lstrip(".")])
            desc = f"Primary full-color Multigravity logo ({ext.lstrip('.').upper()})."
            desc_zh = f"彩色主 Multigravity Logo（{ext.lstrip('.').upper()}）。"
        elif stem == "app-icon-rounded-1024":
            tags.extend(["app-icon", "squircle", "rounded", "transparent", "alpha"])
            desc = "1024x1024 iOS continuous-curvature squircle App Icon with clean transparent corners."
            desc_zh = "1024×1024 iOS 连续曲率圆角 App Icon（纯透明四角）。"
        elif stem == "app-icon-1024":
            tags.extend(["app-icon", "square", "full-bleed"])
            desc = "1024x1024 full-bleed square App Icon for platforms that apply their own corner mask."
            desc_zh = "1024×1024 满幅方形 App Icon（适用于系统自动裁切圆角的平台）。"
        elif stem == "avatar-circle-1024":
            tags.extend(["avatar", "circle", "social", "transparent", "alpha"])
            desc = "1024x1024 circular social avatar with clean transparent alpha outside the circle."
            desc_zh = "1024×1024 圆形社交媒体透明底头像。"
        else:
            desc = f"Multigravity brand asset ({p.name})."
            desc_zh = f"Multigravity 品牌资产（{p.name}）。"
        return asset_id, "brand", None, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if top == "02-ready-to-post":
        lang = parts[1]
        asset_id = f"ready-to-post/{lang}/{stem}"
        theme = "light" if "light" in stem else "dark"
        if "lineup" in stem or "ipad-iphone" in stem:
            device = "multi"
        elif "ipad" in stem:
            device = "ipad"
        elif "watch" in stem:
            device = "watch"
        else:
            device = "iphone"
        meta = READY_TO_POST_META.get(stem)
        extra_tags = meta[0] if meta else []
        tags = (
            ["ready-to-post", "social", "16x9", "jpg", lang]
            + _theme_mode_tags(theme)
            + extra_tags
            + _extract_feature_tags(stem)
        )
        if meta:
            desc = f"{meta[1]} ({lang.upper()})"
            desc_zh = f"{meta[2]}（{'中文' if lang == 'zh' else '英文'}）"
        else:
            desc = f"Ready-to-post 16:9 social visual ({lang.upper()}, {theme} studio): {stem}."
            desc_zh = f"精选即发 16:9 社交配图（{'中文' if lang == 'zh' else '英文'}，{theme}）：{stem}。"
        return asset_id, "ready-to-post", lang, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if top == "03-blender-renders":
        sub = parts[1]  # studio-dark | studio-light | transparent
        lang = parts[2]
        asset_id = f"blender-renders/{sub}/{lang}/{stem}"
        if sub == "studio-dark":
            theme = "dark"
        elif sub == "studio-light":
            theme = "light"
        else:
            theme = "light" if "light" in stem else "dark"
        if "lineup" in stem or "ipad-iphone" in stem:
            device = "multi"
        elif "ipad" in stem:
            device = "ipad"
        elif "watch" in stem:
            device = "watch"
        else:
            device = "iphone"
        tags = ["3d", "blender", "cycles", sub, lang] + _theme_mode_tags(theme)
        if sub == "transparent":
            tags.extend(["transparent", "alpha", "cutout", "video-overlay", "remotion"])
        elif sub == "studio-light":
            tags.extend(["porcelain", "light-studio"])
        else:
            tags.extend(["obsidian", "dark-studio", "keynote"])
        meta = BLENDER_RENDER_META.get(stem)
        if meta:
            tags.extend(meta[0])
            desc = f"{meta[1]} ({lang.upper()})"
            desc_zh = f"{meta[2]}（{'中文' if lang == 'zh' else '英文'}）"
        else:
            desc = f"Blender Cycles 3D hardware render ({sub}, {lang.upper()}): {stem}."
            desc_zh = f"Blender Cycles 3D 硬件渲染（{sub}，{'中文' if lang == 'zh' else '英文'}）：{stem}。"
        tags.extend(_extract_feature_tags(stem))
        return asset_id, "blender-renders", sub, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if top == "04-raw-screenshots":
        lang = parts[1]
        sub = parts[2]  # android | duo | ipad | iphone-dark | iphone-light | watch
        asset_id = f"raw-screenshots/{lang}/{sub}/{stem}"
        if sub == "iphone-dark":
            device, theme = "iphone", "dark"
        elif sub == "iphone-light":
            device, theme = "iphone", "light"
        elif sub == "watch":
            device, theme = "watch", "dark"
        else:
            device = sub
            theme = "light" if "light" in stem else "dark"
        meta = RAW_SCREENSHOT_META.get(f"{sub}/{stem}")
        extra_tags = meta[0] if meta else []
        tags = (
            ["raw-screenshot", "frameless", "native", device, lang]
            + _theme_mode_tags(theme)
            + extra_tags
            + _extract_feature_tags(stem)
        )
        if meta:
            desc = f"Frameless native {device} screenshot ({lang.upper()}, {theme}): {meta[1]}"
            desc_zh = f"无框原生 {device} 截图（{'中文' if lang == 'zh' else '英文'}）：{meta[2]}"
        else:
            desc = f"Frameless native {device} screenshot ({lang.upper()}, {theme} mode): {stem}."
            desc_zh = f"无框原生 {device} 截图（{'中文' if lang == 'zh' else '英文'}，{theme}）：{stem}。"
        return asset_id, "raw-screenshots", sub, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if top == "07-ui-components":
        lang = parts[1]
        asset_id = f"ui-components/{lang}/{stem}"
        theme = "light" if "light" in stem else "dark"
        device = "watch" if stem.startswith("watch-") else "iphone"
        meta = UI_COMPONENT_META.get(stem)
        extra_tags = meta[0] if meta else []
        tags = (
            [
                "ui-component", "atomic", "transparent", "alpha", "cutout",
                "rounded-corners", "remotion", "video-overlay", "thumbnail",
                device, lang,
            ]
            + _theme_mode_tags(theme)
            + extra_tags
            + _extract_feature_tags(stem)
        )
        if meta:
            desc = f"{meta[1]} ({lang.upper()})"
            desc_zh = f"{meta[2]}（{'中文' if lang == 'zh' else '英文'}）"
        else:
            desc = f"Atomic transparent UI component ({stem}, {lang.upper()})."
            desc_zh = f"独立圆角透明 UI 贴片（{stem}，{'中文' if lang == 'zh' else '英文'}）。"
        return asset_id, "ui-components", lang, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if top == "06-creator-brief":
        asset_id = f"creator-brief/{stem}"
        if stem.endswith("-zh"):
            lang = "zh"
        elif stem.endswith("-en"):
            lang = "en"
        else:
            lang = "neutral"
        theme = "neutral"
        device = "multi"
        tags = ["creator-brief", "docs"]
        if stem == "blender-rigs-manifest":
            tags.extend(["blender", "rigs", "manifest", "blend", "glb", "json"])
            desc = "Machine-readable manifest of portable Blender 5.x (.blend) and universal glTF 2.0 (.glb) 3D rigs."
            desc_zh = "机器可读的便携 Blender 5.x (.blend) 与通用 glTF 2.0 (.glb) 3D 硬件工程槽位清单。"
        elif stem == "links-and-handles":
            tags.extend(["links", "urls", "handles", "official"])
            desc = "Canonical official URLs, store links, install commands, and @MultigravityApp handle."
            desc_zh = "权威官方链接汇总、双商店地址、一键安装命令与 @MultigravityApp 账号口径。"
        else:
            tags.extend(["fact-sheet", "talking-points", "accuracy", "v1.4.0", lang])
            desc = f"Verified Multigravity v1.4.0 creator fact sheet and security positioning ({lang.upper()})."
            desc_zh = f"经核实的 Multigravity v1.4.0 创作者事实速查表与安全口径（{'中文' if lang == 'zh' else '英文'}）。"
        return asset_id, "creator-brief", None, lang, theme, device, list(dict.fromkeys(tags)), desc, desc_zh

    if rel == "scripts/render_device.py":
        return (
            "scripts/render-device",
            "scripts",
            None,
            "neutral",
            "neutral",
            "multi",
            ["script", "blender", "cli", "python", "3d", "render", "automation"],
            "Cross-platform Blender CLI renderer supporting .blend/.glb screen swapping, auto GPU/CPU selection, dark/light/alpha styles, and clean alpha zeroing.",
            "跨平台 Blender 命令行自动渲染脚本，支持 .blend/.glb 一键换屏、自动选卡、深/浅/透明风格与零污点 Alpha 清零。",
        )

    return f"other/{stem}", "other", None, "neutral", "neutral", "multi", [], f"Repository file {rel}.", f"仓库文件 {rel}。"


def _fetch_gh_release_assets(repo_root: Path) -> Dict[str, Dict[str, Any]]:
    """Best-effort fetch of live GitHub Release asset sizes & digests via gh CLI."""
    try:
        proc = subprocess.run(
            ["gh", "release", "view", "--json", "assets"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
        if proc.returncode != 0:
            return {}
        payload = json.loads(proc.stdout)
        out: Dict[str, Dict[str, Any]] = {}
        for a in payload.get("assets", []):
            name = a.get("name")
            if not name:
                continue
            digest = a.get("digest") or ""
            sha = digest.split("sha256:", 1)[1] if digest.startswith("sha256:") else None
            out[name] = {
                "bytes": a.get("size"),
                "sha256": sha,
                "versioned_url": a.get("url"),
            }
        return out
    except Exception:
        return {}


def _build_releases(
    verifier,
    repo_root: Path,
    rigs_zip: Optional[Path],
    zh_zip: Optional[Path],
    en_zip: Optional[Path],
    skip_gh: bool,
) -> List[Dict[str, Any]]:
    gh_assets = {} if skip_gh else _fetch_gh_release_assets(repo_root)

    def _zip_meta(name: str, local_path: Optional[Path]) -> Tuple[Optional[int], Optional[str]]:
        if local_path and local_path.is_file():
            return local_path.stat().st_size, verifier.sha256_file(local_path)
        live = gh_assets.get(name, {})
        return live.get("bytes"), live.get("sha256")

    rigs_bytes, rigs_sha = _zip_meta("Multigravity-Blender-Rigs-v1.4.zip", rigs_zip)
    zh_bytes, zh_sha = _zip_meta("Multigravity-Media-Kit-ZH.zip", zh_zip)
    en_bytes, en_sha = _zip_meta("Multigravity-Media-Kit-EN.zip", en_zip)

    releases: List[Dict[str, Any]] = [
        {
            "id": "release/multigravity-blender-rigs-v1.4",
            "name": "Multigravity-Blender-Rigs-v1.4.zip",
            "kind": "blender-rigs",
            "download_url": f"{RELEASE_LATEST_BASE}Multigravity-Blender-Rigs-v1.4.zip",
            "versioned_url": f"{RELEASE_TAG_BASE}Multigravity-Blender-Rigs-v1.4.zip",
            "mime_type": "application/zip",
            "bytes": rigs_bytes,
            "sha256": rigs_sha,
            "lang": "neutral",
            "theme": "neutral",
            "device": "multi",
            "manifest_path": "06-creator-brief/blender-rigs-manifest.json",
            "tags": ["blender", "blend", "glb", "gltf", "3d", "rigs", "source", "procedural-mockup"],
            "description": "Portable Blender 5.x (.blend with packed textures, zero hardcoded paths) + universal glTF 2.0 (.glb for Blender 3.6/4.x, C4D, Spline, Three.js) 3D hardware rigs for MacBook, iPad, iPhone, and Apple Watch.",
            "description_zh": "便携 Blender 5.x（.blend 纹理全打包）+ 通用 glTF 2.0（.glb 兼容 Blender 3.6/4.x、C4D、Spline、Three.js）四端硬件 3D 工程包。",
        },
        {
            "id": "release/multigravity-media-kit-zh",
            "name": "Multigravity-Media-Kit-ZH.zip",
            "kind": "media-pack",
            "download_url": f"{RELEASE_LATEST_BASE}Multigravity-Media-Kit-ZH.zip",
            "versioned_url": f"{RELEASE_TAG_BASE}Multigravity-Media-Kit-ZH.zip",
            "mime_type": "application/zip",
            "bytes": zh_bytes,
            "sha256": zh_sha,
            "lang": "zh",
            "theme": "neutral",
            "device": "multi",
            "tags": ["bundle", "zip", "full-pack", "v1.4.0", "zh"],
            "description": "Complete Chinese (ZH) v1.4.0 creator bundle: brand logos/icons, 12 ready-to-post visuals (3 X sets), 26 Blender 3D dark/light/alpha renders, 14 atomic UI cutouts, 54 raw screenshots, and fact sheet.",
            "description_zh": "中文全量 v1.4.0 创作者打包压缩包：含品牌 Logo/图标、12 张即发图（3 组 X 四图套装）、26 张 Blender 深/浅/透明 3D 渲染、14 张独立 UI 透明贴片、54 张全平台无框原图与事实速查表。",
        },
        {
            "id": "release/multigravity-media-kit-en",
            "name": "Multigravity-Media-Kit-EN.zip",
            "kind": "media-pack",
            "download_url": f"{RELEASE_LATEST_BASE}Multigravity-Media-Kit-EN.zip",
            "versioned_url": f"{RELEASE_TAG_BASE}Multigravity-Media-Kit-EN.zip",
            "mime_type": "application/zip",
            "bytes": en_bytes,
            "sha256": en_sha,
            "lang": "en",
            "theme": "neutral",
            "device": "multi",
            "tags": ["bundle", "zip", "full-pack", "v1.4.0", "en"],
            "description": "Complete English (EN) v1.4.0 creator bundle: brand logos/icons, 12 ready-to-post visuals (3 X sets), 26 Blender 3D dark/light/alpha renders, 14 atomic UI cutouts, 54 raw screenshots, and fact sheet.",
            "description_zh": "英文全量 v1.4.0 创作者打包压缩包：含品牌 Logo/图标、12 张即发图（3 组 X 四图套装）、26 张 Blender 深/浅/透明 3D 渲染、14 张独立 UI 透明贴片、54 张全平台无框原图与事实速查表。",
        },
    ]

    for spec in BROLL_SPECS:
        live = gh_assets.get(spec["name"], {})
        entry = dict(spec)
        if live.get("bytes"):
            entry["bytes"] = live["bytes"]
        if live.get("sha256"):
            entry["sha256"] = live["sha256"]
        entry["download_url"] = f"{RELEASE_LATEST_BASE}{spec['name']}"
        entry["versioned_url"] = live.get("versioned_url") or f"{RELEASE_TAG_BASE}{spec['name']}"
        releases.append(entry)

    return releases


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Generate catalog.json for multigravity-media-kit.")
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to repo root.",
    )
    parser.add_argument(
        "--rigs-zip",
        type=Path,
        default=Path("/tmp/mgy-rigs-stage/Multigravity-Blender-Rigs-v1.4.zip"),
        help="Optional local path to Multigravity-Blender-Rigs-v1.4.zip to compute exact bytes/sha256.",
    )
    parser.add_argument("--zh-zip", type=Path, default=None, help="Optional local path to Multigravity-Media-Kit-ZH.zip.")
    parser.add_argument("--en-zip", type=Path, default=None, help="Optional local path to Multigravity-Media-Kit-EN.zip.")
    parser.add_argument("--no-gh", action="store_true", help="Do not query gh CLI for release asset digests.")
    parser.add_argument("--out", type=Path, default=None, help="Output path (default: <repo>/catalog.json).")
    args = parser.parse_args(argv)

    repo_root = args.repo.resolve()
    script_dir = Path(__file__).resolve().parent
    verifier = _load_verifier_module(script_dir)

    # Collect all local files to index
    file_paths: List[Path] = []
    for dname in ASSET_DIRS:
        d = repo_root / dname
        if not d.is_dir():
            continue
        for p in sorted(d.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                file_paths.append(p)
    for rel in EXTRA_FILES:
        p = repo_root / rel
        if p.is_file():
            file_paths.append(p)

    # Parallel alpha audit for all transparent PNG targets
    transparent_paths = [
        p for p in file_paths
        if _is_transparent_png_rel(p.relative_to(repo_root).as_posix())
    ]
    png_audits: Dict[str, Dict[str, Any]] = {}
    if transparent_paths:
        max_workers = min(os.cpu_count() or 4, len(transparent_paths))
        with concurrent.futures.ProcessPoolExecutor(max_workers=max_workers) as pool:
            results = list(pool.map(_audit_png_worker, [str(p) for p in transparent_paths]))
        for p, res in zip(transparent_paths, results):
            png_audits[p.relative_to(repo_root).as_posix()] = res

    assets: List[Dict[str, Any]] = []
    by_category: Dict[str, int] = {}

    for p in file_paths:
        rel = p.relative_to(repo_root).as_posix()
        asset_id, category, subcategory, lang, theme, device, tags, desc, desc_zh = _classify_asset(rel)
        ext = p.suffix.lower()
        size_bytes = p.stat().st_size
        digest = verifier.sha256_file(p)

        width: Optional[int] = None
        height: Optional[int] = None
        has_alpha = False
        dirty_zero_alpha: Optional[int] = None
        alpha_bbox: Optional[List[int]] = None

        if ext in (".png", ".jpg", ".jpeg", ".svg"):
            width, height = verifier.get_image_dimensions(p)
            if rel in png_audits:
                audit = png_audits[rel]
                has_alpha = bool(audit["is_rgba"] and not audit["error"])
                dirty_zero_alpha = audit["dirty_zero_alpha"]
                if audit["bbox"] is not None:
                    alpha_bbox = audit["bbox"]
            elif ext == ".svg":
                has_alpha = True
                dirty_zero_alpha = 0
            else:
                has_alpha = False
                dirty_zero_alpha = 0

        entry: Dict[str, Any] = {
            "id": asset_id,
            "category": category,
            "subcategory": subcategory,
            "path": rel,
            "raw_url": f"{RAW_BASE_URL}{rel}",
            "mime_type": _mime_for(p),
            "width": width,
            "height": height,
            "bytes": size_bytes,
            "sha256": digest,
            "has_alpha": has_alpha,
            "dirty_zero_alpha": dirty_zero_alpha,
            "lang": lang,
            "theme": theme,
            "device": device,
            "tags": tags,
            "description": desc,
            "description_zh": desc_zh,
        }
        if alpha_bbox is not None:
            entry["alpha_bbox"] = alpha_bbox

        assets.append(entry)
        by_category[category] = by_category.get(category, 0) + 1

    releases = _build_releases(
        verifier=verifier,
        repo_root=repo_root,
        rigs_zip=args.rigs_zip,
        zh_zip=args.zh_zip,
        en_zip=args.en_zip,
        skip_gh=args.no_gh,
    )

    catalog = {
        "schema_version": "1.0.0",
        "repo": REPO_SLUG,
        "release_tag": RELEASE_TAG,
        "branch": BRANCH,
        "raw_base_url": RAW_BASE_URL,
        "release_base_url": RELEASE_LATEST_BASE,
        "docs": {
            "agents": "AGENTS.md",
            "llms": "llms.txt",
            "readme_zh": "README.md",
            "readme_en": "README_EN.md",
            "license": "LICENSE.md",
            "rigs_manifest": "06-creator-brief/blender-rigs-manifest.json",
        },
        "summary": {
            "total_assets": len(assets),
            "total_release_bundles": len(releases),
            "transparent_png_assets": sum(
                1 for a in assets if a["mime_type"] == "image/png" and a["has_alpha"]
            ),
            "by_category": by_category,
        },
        "assets": assets,
        "releases": releases,
    }

    out_path = args.out or (repo_root / "catalog.json")
    out_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Generated {out_path} ({len(assets)} local assets, {len(releases)} release bundles, "
        f"{catalog['summary']['transparent_png_assets']} verified transparent PNGs)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
