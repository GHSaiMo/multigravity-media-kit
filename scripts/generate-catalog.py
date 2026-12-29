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
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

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
        "tags": ["video", "b-roll", "silent", "caption-free", "dynamic-island", "approval", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): expanded Dynamic Island approval flow and live interaction.",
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
        "tags": ["video", "b-roll", "silent", "caption-free", "dynamic-island", "approval", "iphone", "en"],
        "description": "Clean silent iPhone screen recording (EN): expanded Dynamic Island approval flow and live interaction.",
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
        "tags": ["video", "b-roll", "silent", "caption-free", "quota", "tokens", "heatmap", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): 5h/7d quota view, 20-week token heatmap, and model selector.",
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
        "tags": ["video", "b-roll", "silent", "caption-free", "swarm", "plan", "diff", "iphone", "zh"],
        "description": "Clean silent iPhone screen recording (ZH): Swarm collaboration board, Plan review, and inline code diff.",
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
        "tags": ["video", "b-roll", "silent", "caption-free", "ipad", "split-view", "workspace", "zh"],
        "description": "Clean silent iPad screen recording (ZH): dual-pane workspace navigation and large-screen layout.",
    },
]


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


def _classify_asset(rel: str) -> Tuple[str, str, Optional[str], str, str, str, List[str], str]:
    """Return (id, category, subcategory, lang, theme, device, tags, description)."""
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
        elif "logo-mono-dark" in stem:
            theme = "light"
            tags.extend(["logo", "monochrome", "dark-ink", "for-light-bg", ext.lstrip(".")])
            desc = f"Monochrome dark Multigravity logo for light backgrounds ({ext.lstrip('.').upper()})."
        elif "logo-mono-light" in stem:
            theme = "dark"
            tags.extend(["logo", "monochrome", "white", "for-dark-bg", ext.lstrip(".")])
            desc = f"Monochrome white Multigravity logo for dark backgrounds ({ext.lstrip('.').upper()})."
        elif "logo-color" in stem:
            tags.extend(["logo", "color", "primary", ext.lstrip(".")])
            desc = f"Primary full-color Multigravity logo ({ext.lstrip('.').upper()})."
        elif stem == "app-icon-rounded-1024":
            tags.extend(["app-icon", "squircle", "rounded", "transparent", "alpha"])
            desc = "1024x1024 iOS continuous-curvature squircle App Icon with clean transparent corners."
        elif stem == "app-icon-1024":
            tags.extend(["app-icon", "square", "full-bleed"])
            desc = "1024x1024 full-bleed square App Icon for platforms that apply their own corner mask."
        elif stem == "avatar-circle-1024":
            tags.extend(["avatar", "circle", "social", "transparent", "alpha"])
            desc = "1024x1024 circular social avatar with clean transparent alpha outside the circle."
        else:
            desc = f"Multigravity brand asset ({p.name})."
        return asset_id, "brand", None, lang, theme, device, tags, desc

    if top == "02-ready-to-post":
        lang = parts[1]
        asset_id = f"ready-to-post/{lang}/{stem}"
        theme = "light" if "light" in stem else "dark"
        if "lineup" in stem or "ipad-iphone" in stem:
            device = "multi"
        elif "watch" in stem:
            device = "watch"
        else:
            device = "iphone"
        tags = ["ready-to-post", "social", "16x9", "jpg", lang, theme] + _extract_feature_tags(stem)
        desc = f"Ready-to-post 16:9 social visual ({lang.upper()}, {theme} studio): {stem}."
        return asset_id, "ready-to-post", lang, lang, theme, device, list(dict.fromkeys(tags)), desc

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
        tags = ["3d", "blender", "cycles", sub, lang, theme]
        if sub == "transparent":
            tags.extend(["transparent", "alpha", "cutout", "video-overlay", "remotion"])
        elif sub == "studio-light":
            tags.extend(["porcelain", "light-studio"])
        else:
            tags.extend(["obsidian", "dark-studio", "keynote"])
        tags.extend(_extract_feature_tags(stem))
        desc = f"Blender Cycles 3D hardware render ({sub}, {lang.upper()}): {stem}."
        return asset_id, "blender-renders", sub, lang, theme, device, list(dict.fromkeys(tags)), desc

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
        tags = ["raw-screenshot", "frameless", "native", device, lang, theme] + _extract_feature_tags(stem)
        desc = f"Frameless native {device} screenshot ({lang.upper()}, {theme} mode): {stem}."
        return asset_id, "raw-screenshots", sub, lang, theme, device, list(dict.fromkeys(tags)), desc

    if top == "07-ui-components":
        lang = parts[1]
        asset_id = f"ui-components/{lang}/{stem}"
        theme = "light" if "light" in stem else "dark"
        device = "watch" if stem.startswith("watch-") else "iphone"
        tags = [
            "ui-component", "atomic", "transparent", "alpha", "cutout",
            "rounded-corners", "remotion", "video-overlay", "thumbnail",
            device, lang, theme,
        ] + _extract_feature_tags(stem)
        desc_map = {
            "dynamic-island-approval": "Atomic transparent cutout: expanded Dynamic Island Allow/Deny approval pill.",
            "home-widget-4x4": "Atomic transparent cutout: 4x4 iOS Home Screen live 5h/7d quota & active chats widget.",
            "lockscreen-live-activity": "Atomic transparent cutout: iOS Lock Screen interactive Live Activity approval card.",
            "quota-reset-vault": "Atomic transparent cutout: 5h/7d Quota Reset Vault card.",
            "watch-approval-card": "Atomic transparent cutout: rounded 416x496 Apple Watch command approval screen.",
            "watch-complications": "Atomic transparent cutout: rounded 416x496 Apple Watch watchface complications.",
        }
        desc = f"{desc_map.get(stem, f'Atomic transparent UI component ({stem}).')} ({lang.upper()})"
        return asset_id, "ui-components", lang, lang, theme, device, list(dict.fromkeys(tags)), desc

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
        elif stem == "links-and-handles":
            tags.extend(["links", "urls", "handles", "official"])
            desc = "Canonical official URLs, store links, install commands, and @MultigravityApp handle."
        else:
            tags.extend(["fact-sheet", "talking-points", "accuracy", lang])
            desc = f"Verified Multigravity v1.4.0 creator fact sheet and security positioning ({lang.upper()})."
        return asset_id, "creator-brief", None, lang, theme, device, tags, desc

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
        )

    return f"other/{stem}", "other", None, "neutral", "neutral", "multi", [], f"Repository file {rel}."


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
            "tags": ["bundle", "zip", "full-pack", "zh"],
            "description": "Complete Chinese (ZH) creator bundle: brand logos/icons, ready-to-post visuals, Blender 3D dark/light/alpha renders, atomic UI cutouts, raw screenshots, and fact sheet.",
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
            "tags": ["bundle", "zip", "full-pack", "en"],
            "description": "Complete English (EN) creator bundle: brand logos/icons, ready-to-post visuals, Blender 3D dark/light/alpha renders, atomic UI cutouts, raw screenshots, and fact sheet.",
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
        asset_id, category, subcategory, lang, theme, device, tags, desc = _classify_asset(rel)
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
