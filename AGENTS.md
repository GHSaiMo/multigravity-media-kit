# AGENTS.md — Multigravity Media Kit Agent Skill & Execution Guide

> **For external creators' AI Agents (Claude Code, Codex, Antigravity, Cursor, Remotion/Video Agents)**
> 面向外部创作者 AI Agent 的零猜测素材检索、视频合成与 Blender 3D 渲染操作手册（`v1.4.0` 全量资产库：**227 份本地资产 / 53 张零污点透明 PNG / 8 个 Release 分发包**）。

---

## 1. Two-Tier Asset Architecture · 两层资产架构

Do **not** blindly `git clone` large binaries — fetch only what your task needs:

| Tier | Where | What's Inside (`v1.4.0` Inventory) | When to Use |
| :--- | :--- | :--- | :--- |
| **Tier 1: Lightweight Git Repo** (`main`) | `https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/` | [`catalog.json`](catalog.json) (227 local assets + 8 release bundles), [`01-brand/`](01-brand/) (10 files), [`02-ready-to-post/`](02-ready-to-post/) (24 JPGs = 12/lang across 3 X sets), [`03-blender-renders/`](03-blender-renders/) (52 PNGs = 10 dark / 6 light / 10 alpha per lang), [`04-raw-screenshots/`](04-raw-screenshots/) (108 PNGs = 54/lang across 6 device/theme buckets), [`07-ui-components/`](07-ui-components/) (28 atomic rounded-corner Alpha PNGs = 14/lang), [`06-creator-brief/`](06-creator-brief/) (4 docs + [`blender-rigs-manifest.json`](06-creator-brief/blender-rigs-manifest.json)), [`scripts/render_device.py`](scripts/render_device.py), [`scripts/verify-assets.py`](scripts/verify-assets.py) | **Default**: instant single-file `curl` via `raw_url` in `catalog.json`, thumbnails, social grids, Remotion/FFmpeg compositing |
| **Tier 2: GitHub Releases** (`releases/latest`) | `https://github.com/GHSaiMo/multigravity-media-kit/releases/latest` | `Multigravity-Blender-Rigs-v1.4.zip` (~13.1 MiB: `.blend` for Blender 5.x + universal `.glb` for Blender 3.6/4.x/C4D/Spline/Three.js), full `Multigravity-Media-Kit-ZH.zip` & `EN.zip`, and 5 clean silent B-roll MP4s | **On demand**: custom 3D camera angles / swapping user screenshots onto 3D devices, or downloading silent video B-roll |

**Zero-binary Git rule**: Never commit `.blend`, `.glb`, `.mp4`, or `.zip` into this repo.

---

## 2. Workflow A: Single-Asset & v1.4.0 Semantic Tag Lookup · 免克隆按标签秒取

Always start from `catalog.json` instead of guessing filenames:

```bash
# 1. Pull the live machine-readable index (~284 KB, bilingual descriptions + full SHA-256)
curl -fsSL https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/catalog.json -o /tmp/mgy-catalog.json

# 2. Query any v1.4.0 feature across 3D renders, atomic UI cutouts, and raw screenshots (jq)
jq -r '.assets[] | select((.tags | index("scheduled-prompts")) and .lang == "en") | [.category, .id, .width, .height, .raw_url] | @tsv' /tmp/mgy-catalog.json

# 3. Grab an entire Ready-to-Post X 4-image set (x-set-1 | x-set-2 | x-set-3)
jq -r '.assets[] | select((.tags | index("x-set-2")) and .lang == "zh") | .raw_url' /tmp/mgy-catalog.json

# 4. Query verified transparent PNGs (dirty_zero_alpha == 0) for Remotion / video overlays
jq -r '.assets[] | select(.has_alpha == true and .lang == "en" and (.tags | index("model-picker"))) | [.id, .width, .height, .raw_url] | @tsv' /tmp/mgy-catalog.json

# 5. Python one-liner (zero jq dependency): find Guest Share / Context Breakdown / Font Slider assets
python3 -c '
import json
cat = json.load(open("/tmp/mgy-catalog.json"))
for a in cat["assets"]:
    if a["lang"] == "zh" and any(t in a["tags"] for t in ("guest-share", "context-breakdown", "font-slider")):
        print(a["category"], a["id"], "{}x{}".format(a["width"], a["height"]), a["raw_url"])
'

# 6. Download exact needed asset directly
curl -fsSL "$(jq -r '.assets[] | select(.id == "ui-components/en/share-from-here-card") | .raw_url' /tmp/mgy-catalog.json)" \
  -o share-from-here-card.png
```

### Canonical Filter Fields & `v1.4.0` Semantic Tag Taxonomy

Key fields on every entry in `catalog.json` (`assets[]`):
- `category`: `brand` (10) | `ready-to-post` (24) | `blender-renders` (52) | `raw-screenshots` (108) | `ui-components` (28) | `creator-brief` (4) | `scripts` (1)
- `lang`: `zh` | `en` | `neutral`
- `theme`: `dark` | `light` | `neutral` (mirrored by tags `dark-mode` / `light-mode`)
- `device`: `iphone` | `ipad` | `watch` | `duo` | `android` | `multi` | `brand`
- `has_alpha`: `true` for all **53 verified transparent PNGs** (`dirty_zero_alpha == 0` guaranteed by `scripts/verify-assets.py`)
- `description` (English) & `description_zh` (Chinese), `width`, `height`, `bytes`, `sha256`, `raw_url`, `tags`

**High-Signal `v1.4.0` Feature Tags** (query with `select(.tags | index("<tag>"))`):

| Tag | Feature / Creator Topic | Matching Asset Layers |
| :--- | :--- | :--- |
| `scheduled-prompts` · `quota-reset-1m` | In-chat Scheduled Sends ("Next 5h Reset +1m" preset, pending queue card, 20m grace guard) | Ready-to-Post (`x-set-2`), Dark/Light/Alpha 3D, UI Cutouts (`scheduled-prompt-sheet`, `scheduled-queue-card`), Raw Dark & Light |
| `guest-share` · `share-from-here` | "Share Chat from Here" time-limited guest links (`30m/1h/2h/6h`) + approval gate | UI Cutout (`share-from-here-card`), Raw Dark (`13-share-from-here`) |
| `notification-center` · `multi-host` | Redesigned Notification Center (search, Project/Host facets, filter chips) | Ready-to-Post (`x-set-2`), Dark/Light/Alpha 3D, UI Cutout (`notification-filter-panel`), Raw Dark & Light |
| `model-picker` · `gemini-4-neon` | Dual-column Model Picker (Gemini 4 Neon effort tiers, Orchestrator, Claude Opus 5.5) | Ready-to-Post (`x-set-3`), Dark/Alpha 3D, UI Cutout (`model-picker-sheet`), Raw Dark & Light |
| `workflow-subagents` · `swarm` | Multi-Agent `run_workflow` parallel sub-agents & `/swarm` hexagonal hive | Ready-to-Post (`x-set-3`), Dark/Alpha 3D, Raw iPhone / iPad / Duo (Dark & Light) |
| `context-breakdown` · `auto-compact` | Live Context Breakdown (TPS/TTFT, One-Tap Compact, Top-3 consumers) | Dark 3D (`iphone-context-dark`), UI Cutout (`context-breakdown-card`), Raw Dark (`19-context-breakdown`, `20-settings-alerts-compact`) |
| `font-slider` | 9-tier Text Size slider (`110%` fine steps) + live Markdown/Swift bubble preview | Light 3D (`iphone-font-slider-light`), UI Cutout (`font-slider-preview`), Raw Dark & Light |
| `onboarding-ai-install` | "Ask Desktop AI to Install [Recommended]" copyable onboarding prompt card | UI Cutout (`ai-install-prompt-card`), Raw Dark & Light |
| `pinned-sort` · `launchpad` · `gesture-guide` · `automations` | Home Pinned + 3-state Sort, New Chat Launchpad `/`, 8-tip Gestures guide, Cron Automations | Raw Dark (`15-home-pinned-sort`, `17-launchpad-slash`, `22-gesture-tips-guide`, `23-automations-tasks`) |
| `x-set-1` · `x-set-2` · `x-set-3` | Pre-curated 4-image X Ready-to-Post sets (Flagship / v1.4.0 New / Multi-Agent Pro) | Ready-to-Post (`02-ready-to-post/{zh,en}/01..12.jpg`) |

---

## 3. Workflow B: Video / Remotion / Thumbnail Compositing · 视频与封面合成

For CapCut, Premiere, DaVinci Resolve, Remotion, Motion Canvas, or HTML/Canvas thumbnails:

1. **Full 3D Hardware Cutouts (10/lang = 20 PNGs)** → `03-blender-renders/transparent/{zh,en}/`:
   - `lineup-4devices-alpha.png` (`1739×636`) — MacBook + iPad + iPhone + Watch hero lineup
   - `iphone-island-alpha.png` (`503×988`) — iPhone Dynamic Island expanded approval + widget
   - `watch-approval-alpha.png` (`592×999`) — Apple Watch 46mm full unclipped band approval
   - `iphone-home-light-alpha.png` (`502×989`) — Native `v1.4.0` Light Mode iPhone
   - `ipad-plan-light-alpha.png` (`767×992`) — Native `v1.4.0` Light Mode iPad Plan approval
   - `iphone-scheduled-alpha.png` (`503×988`) — `v1.4.0` Scheduled Prompt (`+1m` reset)
   - `iphone-notifications-alpha.png` (`507×988`) — `v1.4.0` Notification Center search & filters
   - `iphone-models-alpha.png` (`506×989`) — `v1.4.0` Dual-Column Model Picker
   - `iphone-quota-alpha.png` (`505×988`) — 5h/Weekly Quotas & Banked Reset Vault
   - `ipad-workflow-dark-alpha.png` (`771×992`) — iPad Pro 13" Dark dual-pane parallel sub-agents
   - All transparent 3D cutouts are **tight-cropped with exact 32px transparent padding**, zero clipped edges, and **`dirty_zero_alpha == 0`** (zero OIDN/glare halo when scaled or composited over dark/colored backgrounds).
2. **Atomic Floating UI Cutouts (14/lang = 28 PNGs)** → `07-ui-components/{zh,en}/` (4× supersampled Apple `.continuous` rounded-corner Alpha PNGs ready for spring pop-ins, picture-in-picture callouts, and Remotion `<Img>` layers):
   - **System & Watch (6)**: `dynamic-island-approval.png`, `lockscreen-live-activity.png`, `home-widget-4x4.png`, `quota-reset-vault.png`, `watch-approval-card.png`, `watch-complications.png`
   - **v1.4.0 Feature Cards (8)**: `scheduled-prompt-sheet.png`, `scheduled-queue-card.png`, `share-from-here-card.png`, `notification-filter-panel.png`, `model-picker-sheet.png` (dual-card union with pure transparent gap), `context-breakdown-card.png`, `font-slider-preview.png`, `ai-install-prompt-card.png`
3. **Brand Marks (5 transparent PNGs + 3 SVGs)** → `01-brand/`:
   - Prefer `logo-color.svg` / `logo-mono-light.svg` (on dark) / `logo-mono-dark.svg` (on light) for vector scaling;
   - Use `app-icon-rounded-1024.png` (Apple continuous-curvature squircle, transparent corners) for overlays and `avatar-circle-1024.png` (true circular alpha cutout) for badges/avatars.
4. **Silent Video B-Roll (5 MP4s)** → `releases[]` in `catalog.json` (`kind == "video-broll"`):
   - Caption-free, music-free, watermark-free MP4 clips (`broll-iphone-island-approval-{zh,en}.mp4`, `broll-iphone-quota-tokens-zh.mp4`, `broll-iphone-swarm-plan-diff-zh.mp4`, `broll-ipad-split-workspace-zh.mp4`).

---

## 4. Workflow C: Custom 3D Rendering With User Screenshots · 自定义 3D 换屏渲染

When a creator wants their **own screenshot** or a **custom camera angle** rendered on the 3D hardware rigs:

### Step 1: Inspect local Blender version & rig manifest
```bash
blender --version
curl -fsSL https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/06-creator-brief/blender-rigs-manifest.json
```

**Format selection rule (CRITICAL)**:
- **Blender 5.x** → use `blend/*.blend` (packed native Cycles studio materials, lighting, and cameras; zero broken paths).
- **Blender 3.6 / 4.x, Cinema 4D, Spline, Three.js, Keynote** → use `glb/*.glb` (universal glTF 2.0 device meshes; Blender 5.x `.blend` files cannot be opened directly in Blender 4.x).

### Step 2: Download the rig bundle + CLI renderer
```bash
# Download portable rigs from GitHub Releases (latest)
curl -fL https://github.com/GHSaiMo/multigravity-media-kit/releases/latest/download/Multigravity-Blender-Rigs-v1.4.zip \
  -o /tmp/Multigravity-Blender-Rigs-v1.4.zip
unzip -q /tmp/Multigravity-Blender-Rigs-v1.4.zip -d /tmp/mgy-rigs

# Download cross-platform Blender render CLI
curl -fsSL https://raw.githubusercontent.com/GHSaiMo/multigravity-media-kit/main/scripts/render_device.py \
  -o /tmp/render_device.py
```

### Step 3: Render with [`scripts/render_device.py`](scripts/render_device.py)
`render_device.py` automatically selects the fastest compute backend (`OPTIX -> CUDA -> METAL -> HIP -> CPU`), disables Glare compositing for `alpha`/`light` modes, auto-calibrates screen tone (`--tone auto|dark|light`), supports isolating a single device from the lineup (`--device iphone|ipad|watch|macbook`), and zeros RGB where `alpha == 0` so Cycles OIDN never leaks halo pixels:

```bash
# Example 1: Swap user iPhone screenshot -> tight-cropped transparent Alpha PNG (Blender 5.x)
blender -b --python /tmp/render_device.py -- \
  --input /tmp/mgy-rigs/blend/multigravity-iphone-hero.blend \
  --screen /path/to/user_iphone_1206x2622.png \
  --style alpha --tight-crop --pad 32 --samples 64 \
  --out /tmp/iphone-custom-alpha.png

# Example 2: Blender 4.x using universal .glb -> Porcelain Light Studio render
blender -b --python /tmp/render_device.py -- \
  --input /tmp/mgy-rigs/glb/multigravity-iphone-hero.glb \
  --screen /path/to/user_iphone_1206x2622.png \
  --style light --angle right --samples 64 --res 1920x1080 \
  --out /tmp/iphone-custom-light.png

# Example 3: Multi-device lineup screen mapping (accepts MGY_Screen_* or device alias)
blender -b --python /tmp/render_device.py -- \
  --input /tmp/mgy-rigs/blend/multigravity-lineup-4devices.blend \
  --screen-map MGY_Screen_iPhone=/path/to/iphone.png \
  --screen-map MGY_Screen_iPad=/path/to/ipad.png \
  --screen-map MGY_Screen_Watch=/path/to/watch.png \
  --style dark --samples 64 --res 1920x1080 \
  --out /tmp/lineup-custom-dark.png
```

All key flags: `--input`, `--screen`, `--screen-map MATERIAL_OR_SLOT=PATH` (repeatable), `--device`, `--style dark|light|alpha`, `--tone auto|dark|light`, `--engine cycles|eevee`, `--samples`, `--res WxH`, `--angle front|left|right`, `--fill`, `--lens`, `--tight-crop`, `--pad 32`, `--out`.

**Expected Screen Aspect Ratios** (from [`06-creator-brief/blender-rigs-manifest.json`](06-creator-brief/blender-rigs-manifest.json) — match before swapping to avoid stretching):
- `MGY_Screen_iPhone`: `1206×2622` (~`9 : 19.5` portrait)
- `MGY_Screen_iPad`: `2064×2752` (`3 : 4` portrait)
- `MGY_Screen_Watch`: `416×496` (46mm watchOS)
- `MGY_Screen_MacBook`: `2840×1620` (~`16 : 9.1`)

### Step 4: Verify custom transparent PNG output (optional zero-dependency gate)
```bash
python3 scripts/verify-assets.py --check-png /tmp/iphone-custom-alpha.png --require-margin 16
```

---

## 5. Brand, Visual & Fact Accuracy Rules · 品牌与事实红线

When generating thumbnails, video scripts, social posts, or Remotion compositions:

1. **Zero-Magenta Policy (零洋红规范)**:
   - **NEVER** use neon magenta, fuchsia, or bright purple-pink (`#FF00FF`, `#D946EF`, `#BF5AF2`, `#A855F7`, `#EC4899`) in graphics, glows, pills, or backgrounds.
   - Use the official Apple HIG palette in [`01-brand/brand-colors.md`](01-brand/brand-colors.md): Indigo `#5E5CE6`/`#5856D6`, Blue `#0A84FF`/`#007AFF`, Amber `#FF9F0A`/`#FF9500`, Emerald `#30D158`/`#34C759`, Red `#FF453A`/`#FF3B30`, Cyan `#64D2FF`/`#5AC8FA`.
2. **Official Links & Handle**:
   - Official X (Twitter): **`@MultigravityApp`** (`https://x.com/MultigravityApp`) — never invent or use outdated personal handles.
   - Website: `https://multigravity.app/` · Main repo: `https://github.com/GHSaiMo/antigravity-mobile`
   - Full verified URLs: [`06-creator-brief/links-and-handles.md`](06-creator-brief/links-and-handles.md).
3. **Accurate Product & Security Positioning**:
   - **Accurate**: Independent, MIT open-source native mobile companion for Google Antigravity (iOS, iPadOS, watchOS, Android, Web). Runs a local-first Go gateway (`mgy`) on the user's host; connects via LAN, Tailscale, IPv6, or zero-knowledge E2EE relay; **no Google password stored on the phone**.
   - **Forbidden mislabeling**: NEVER describe Multigravity as a "reverse proxy (账号反代)", "API bypass / quota crack (绕过限流/破解)", or an "official Google product".
4. **3D Hardware Legal Note**:
   - All 3D phone/tablet/laptop/watch models are **procedural generic hardware mockups** for editorial/showcase use. Do not imply endorsement by Apple Inc. or Google LLC. See [`LICENSE.md`](LICENSE.md).

---

## 6. Repo Maintainer QA Gate · 仓库验收门禁

Before committing or cutting a release in this repository, run:

```bash
python3 scripts/verify-assets.py
```

Exit code must be `0` (verifies zero dirty alpha pixels across all **53 transparent PNGs**, >=16px margin on all 20 transparent 3D cutouts, zero broken Markdown links/images, 100% `catalog.json` hash/dimension sync across all **227 local assets**, and zero `.blend`/`.glb`/`.mp4`/`.zip` files in Git).
