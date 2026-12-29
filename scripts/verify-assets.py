#!/usr/bin/env python3
"""
Multigravity Media Kit — Hard QA & Asset Integrity Gate.

Zero third-party dependencies required (pure Python 3.9+ stdlib, with optional
Pillow acceleration when available). Works identically on macOS and Linux.

Checks enforced (non-zero exit code on ANY violation):
  1. Transparent PNG Integrity Gate:
     - All PNGs in 03-blender-renders/transparent/
     - All PNGs in 07-ui-components/
     - Transparent brand PNGs in 01-brand/ (avatar-circle-1024.png,
       app-icon-rounded-1024.png, logo-*-1024.png)
     Rules:
       * Must be RGBA (PNG color_type == 6, 8-bit or 16-bit)
       * All 4 corners must have alpha == 0
       * ZERO pixels with alpha == 0 and non-zero RGB (dirtyZeroAlpha == 0)
       * Non-empty (at least 1 pixel with alpha > 0)
       * For 03-blender-renders/transparent/: non-zero alpha bounding box
         must stay >= 16px inside canvas edges (min_x >= 16, min_y >= 16,
         max_x <= w - 17, max_y <= h - 17)
  2. Markdown Local Link & Image Integrity Gate:
     - README.md, README_EN.md, AGENTS.md, 05-video-broll/README.md,
       01-brand/brand-colors.md, LICENSE.md, and 06-creator-brief/*.md
     - Validates both Markdown links/images and HTML src/href attributes
     - Flags stale @GHSaiMo X handle references (official handle: @MultigravityApp)
  3. catalog.json Integrity & Completeness Gate:
     - Every entry in catalog.json['assets'] must exist locally with exact
       bytes, sha256, dimensions (for images), raw_url, and clean alpha fields
     - Every image file in 01-brand/, 02-ready-to-post/, 03-blender-renders/,
       04-raw-screenshots/, and 07-ui-components/ must be indexed in catalog.json
  4. Forbidden Binary Artifacts Gate:
     - Fails if any .blend, .blend1, .glb, .mp4, or .zip exists in the git
       working tree or git index.

Usage:
  python3 scripts/verify-assets.py
  python3 scripts/verify-assets.py --check-png path/to/output.png [--require-margin 16]
  python3 scripts/verify-assets.py --json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

REPO_SLUG = "GHSaiMo/multigravity-media-kit"
RAW_BASE_URL = f"https://raw.githubusercontent.com/{REPO_SLUG}/main/"

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".svg", ".webp"}
FORBIDDEN_EXTS = {".blend", ".blend1", ".glb", ".mp4", ".zip"}

CATALOG_IMAGE_DIRS = (
    "01-brand",
    "02-ready-to-post",
    "03-blender-renders",
    "04-raw-screenshots",
    "07-ui-components",
)

MARKDOWN_CHECK_FILES = (
    "README.md",
    "README_EN.md",
    "AGENTS.md",
    "05-video-broll/README.md",
    "01-brand/brand-colors.md",
    "LICENSE.md",
)

TRANSPARENT_BRAND_EXACT = {
    "01-brand/avatar-circle-1024.png",
    "01-brand/app-icon-rounded-1024.png",
}

MARGIN_MIN_PX = 16

try:
    from PIL import Image as _PILImage  # type: ignore
except ImportError:
    _PILImage = None


@dataclass
class PngAuditResult:
    path: str
    width: int
    height: int
    bit_depth: int
    color_type: int
    interlace: int
    is_rgba: bool
    corners: Dict[str, int]
    dirty_zero_alpha: int
    visible_pixels: int
    bbox: Optional[Tuple[int, int, int, int]]  # (min_x, min_y, max_x, max_y)
    error: Optional[str] = None


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def parse_png_ihdr(path: Path) -> Tuple[int, int, int, int, int]:
    """Return (width, height, bit_depth, color_type, interlace) from PNG IHDR."""
    with path.open("rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Not a valid PNG signature")
    chunk_len = struct.unpack(">I", header[8:12])[0]
    chunk_type = header[12:16]
    if chunk_type != b"IHDR" or chunk_len != 13:
        raise ValueError(f"Invalid IHDR chunk: {chunk_type!r} len={chunk_len}")
    w, h, bd, ct, _comp, _flt, inter = struct.unpack(">IIBBBBB", header[16:29])
    return w, h, bd, ct, inter


def parse_jpeg_dimensions(path: Path) -> Tuple[int, int]:
    """Return (width, height) from JPEG SOF marker."""
    with path.open("rb") as f:
        data = f.read()
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        raise ValueError("Not a valid JPEG file")
    i = 2
    n = len(data)
    sof_markers = {
        0xC0, 0xC1, 0xC2, 0xC3,
        0xC5, 0xC6, 0xC7,
        0xC9, 0xCA, 0xCB,
        0xCD, 0xCE, 0xCF,
    }
    while i < n:
        if data[i] != 0xFF:
            i += 1
            continue
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            break
        marker = data[i]
        i += 1
        if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
            continue
        if i + 2 > n:
            break
        seg_len = struct.unpack(">H", data[i : i + 2])[0]
        if seg_len < 2 or i + seg_len > n:
            break
        if marker in sof_markers:
            if seg_len < 7:
                raise ValueError("Truncated JPEG SOF segment")
            h, w = struct.unpack(">HH", data[i + 3 : i + 7])
            return w, h
        i += seg_len
    raise ValueError("No SOF marker found in JPEG")


def parse_svg_dimensions(path: Path) -> Tuple[Optional[int], Optional[int]]:
    """Parse integer (width, height) from SVG root attributes or viewBox."""
    try:
        tree = ET.parse(str(path))
        root = tree.getroot()
    except Exception:
        return None, None

    def _num(val: Optional[str]) -> Optional[int]:
        if not val:
            return None
        m = re.match(r"^\s*([0-9]+(?:\.[0-9]+)?)\s*(?:px)?\s*$", val)
        if not m:
            return None
        return int(round(float(m.group(1))))

    w = _num(root.attrib.get("width"))
    h = _num(root.attrib.get("height"))
    if w is not None and h is not None:
        return w, h
    vb = root.attrib.get("viewBox") or root.attrib.get("viewbox")
    if vb:
        parts = re.split(r"[\s,]+", vb.strip())
        if len(parts) == 4:
            try:
                return int(round(float(parts[2]))), int(round(float(parts[3])))
            except ValueError:
                pass
    return w, h


def get_image_dimensions(path: Path) -> Tuple[Optional[int], Optional[int]]:
    ext = path.suffix.lower()
    if ext == ".png":
        w, h, _, _, _ = parse_png_ihdr(path)
        return w, h
    if ext in (".jpg", ".jpeg"):
        return parse_jpeg_dimensions(path)
    if ext == ".svg":
        return parse_svg_dimensions(path)
    return None, None


def _scan_rgba8_buffer(
    buf: bytes, width: int, height: int
) -> Tuple[Dict[str, int], int, int, Optional[Tuple[int, int, int, int]]]:
    """Scan contiguous 8-bit un-premultiplied RGBA buffer."""
    stride = width * 4
    corners = {
        "tl": buf[3],
        "tr": buf[stride - 1],
        "bl": buf[(height - 1) * stride + 3],
        "br": buf[height * stride - 1],
    }
    dirty = 0
    visible = 0
    min_x, min_y, max_x, max_y = width, height, -1, -1
    zero_row = bytes(stride)
    little = sys.byteorder == "little"
    mv = memoryview(buf)

    for y in range(height):
        row = mv[y * stride : (y + 1) * stride]
        if row == zero_row:
            continue
        u32 = row.cast("I")
        row_first = -1
        row_last = -1
        if little:
            for x, v in enumerate(u32):
                if v >= 0x01000000:
                    visible += 1
                    if row_first == -1:
                        row_first = x
                    row_last = x
                elif v != 0:
                    dirty += 1
        else:
            for x, v in enumerate(u32):
                if (v & 0xFF) != 0:
                    visible += 1
                    if row_first == -1:
                        row_first = x
                    row_last = x
                elif v != 0:
                    dirty += 1
        if row_first != -1:
            if y < min_y:
                min_y = y
            if y > max_y:
                max_y = y
            if row_first < min_x:
                min_x = row_first
            if row_last > max_x:
                max_x = row_last

    bbox = (min_x, min_y, max_x, max_y) if visible > 0 else None
    return corners, dirty, visible, bbox


def _unfilter_scanline(
    ft: int, line: bytearray, prev: bytearray, bpp: int, stride: int
) -> None:
    if ft == 0:
        return
    if ft == 1:  # Sub
        for i in range(bpp, stride):
            line[i] = (line[i] + line[i - bpp]) & 0xFF
        return
    if ft == 2:  # Up
        for i in range(stride):
            line[i] = (line[i] + prev[i]) & 0xFF
        return
    if ft == 3:  # Average
        for i in range(bpp):
            line[i] = (line[i] + (prev[i] >> 1)) & 0xFF
        for i in range(bpp, stride):
            line[i] = (line[i] + ((line[i - bpp] + prev[i]) >> 1)) & 0xFF
        return
    if ft == 4:  # Paeth
        for i in range(bpp):
            line[i] = (line[i] + prev[i]) & 0xFF
        for i in range(bpp, stride):
            a = line[i - bpp]
            b = prev[i]
            c = prev[i - bpp]
            p = a + b - c
            pa = p - a if p >= a else a - p
            pb = p - b if p >= b else b - p
            pc = p - c if p >= c else c - p
            pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
            line[i] = (line[i] + pr) & 0xFF
        return
    raise ValueError(f"Unsupported PNG filter type: {ft}")


def audit_png_rgba(path_str: str) -> PngAuditResult:
    """
    Decode raw un-premultiplied RGBA pixel data from a PNG file and compute:
      - RGBA mode verification (IHDR color_type == 6)
      - 4 corner alpha values
      - exact dirtyZeroAlpha count (alpha == 0 with non-zero R/G/B)
      - visible pixel count and non-zero alpha bounding box
    """
    path = Path(path_str)
    try:
        data = path.read_bytes()
    except Exception as exc:
        return PngAuditResult(
            path=path_str, width=0, height=0, bit_depth=0, color_type=-1,
            interlace=0, is_rgba=False, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None, error=f"Read error: {exc}",
        )

    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return PngAuditResult(
            path=path_str, width=0, height=0, bit_depth=0, color_type=-1,
            interlace=0, is_rgba=False, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None, error="Invalid PNG signature",
        )

    pos = 8
    idat = bytearray()
    w = h = bd = ct = inter = 0
    seen_ihdr = False
    while pos + 12 <= len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        chunk_start = pos + 8
        chunk_end = chunk_start + length
        if chunk_end + 4 > len(data):
            return PngAuditResult(
                path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
                interlace=inter, is_rgba=(ct == 6), corners={},
                dirty_zero_alpha=0, visible_pixels=0, bbox=None,
                error=f"Truncated PNG chunk {ctype!r}",
            )
        chunk = data[chunk_start:chunk_end]
        pos = chunk_end + 4
        if ctype == b"IHDR":
            w, h, bd, ct, _comp, _flt, inter = struct.unpack(">IIBBBBB", chunk)
            seen_ihdr = True
        elif ctype == b"IDAT":
            idat.extend(chunk)
        elif ctype == b"IEND":
            break

    if not seen_ihdr or w <= 0 or h <= 0:
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=False, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None, error="Missing or invalid IHDR",
        )

    if ct != 6:
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=False, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None,
            error=f"Non-RGBA PNG (color_type={ct}, expected 6=RGBA)",
        )

    # Fast path: use Pillow if available for 8-bit RGBA (preserves un-premultiplied bytes)
    if _PILImage is not None and bd == 8:
        try:
            with _PILImage.open(path) as img:
                if img.mode == "RGBA":
                    corners, dirty, visible, bbox = _scan_rgba8_buffer(
                        img.tobytes(), w, h
                    )
                    return PngAuditResult(
                        path=path_str, width=w, height=h, bit_depth=bd,
                        color_type=ct, interlace=inter, is_rgba=True,
                        corners=corners, dirty_zero_alpha=dirty,
                        visible_pixels=visible, bbox=bbox,
                    )
        except Exception:
            pass  # Fall back to pure-Python decoder

    if inter != 0:
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=True, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None,
            error="Interlaced Adam7 PNG without Pillow installed is unsupported",
        )

    if bd not in (8, 16):
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=True, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None,
            error=f"Unsupported RGBA bit depth: {bd}",
        )

    try:
        raw = zlib.decompress(bytes(idat))
    except Exception as exc:
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=True, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None, error=f"zlib decompress failed: {exc}",
        )

    bpp = 4 if bd == 8 else 8
    stride = w * bpp
    expected_len = h * (stride + 1)
    if len(raw) < expected_len:
        return PngAuditResult(
            path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
            interlace=inter, is_rgba=True, corners={}, dirty_zero_alpha=0,
            visible_pixels=0, bbox=None,
            error=f"Truncated IDAT payload: got {len(raw)}, need {expected_len}",
        )

    prev = bytearray(stride)
    zero_row = bytes(stride)
    corners: Dict[str, int] = {}
    dirty = 0
    visible = 0
    min_x, min_y, max_x, max_y = w, h, -1, -1
    little = sys.byteorder == "little"
    off = 0

    for y in range(h):
        ft = raw[off]
        off += 1
        line = bytearray(raw[off : off + stride])
        off += stride
        _unfilter_scanline(ft, line, prev, bpp, stride)
        prev = line

        if bd == 8:
            if y == 0:
                corners["tl"] = line[3]
                corners["tr"] = line[stride - 1]
            if y == h - 1:
                corners["bl"] = line[3]
                corners["br"] = line[stride - 1]
            if line == zero_row:
                continue
            alphas = line[3::4]
            if not any(alphas):
                u32 = memoryview(line).cast("I")
                dirty += sum(1 for v in u32 if v)
                continue
            u32 = memoryview(line).cast("I")
            row_first = -1
            row_last = -1
            if little:
                for x, v in enumerate(u32):
                    if v >= 0x01000000:
                        visible += 1
                        if row_first == -1:
                            row_first = x
                        row_last = x
                    elif v != 0:
                        dirty += 1
            else:
                for x, v in enumerate(u32):
                    if (v & 0xFF) != 0:
                        visible += 1
                        if row_first == -1:
                            row_first = x
                        row_last = x
                    elif v != 0:
                        dirty += 1
        else:
            # 16-bit RGBA (big-endian channels per PNG spec)
            if y == 0:
                corners["tl"] = (line[6] << 8) | line[7]
                corners["tr"] = (line[stride - 2] << 8) | line[stride - 1]
            if y == h - 1:
                corners["bl"] = (line[6] << 8) | line[7]
                corners["br"] = (line[stride - 2] << 8) | line[stride - 1]
            if line == zero_row:
                continue
            row_first = -1
            row_last = -1
            for x in range(w):
                base = x * 8
                a16 = (line[base + 6] << 8) | line[base + 7]
                if a16 > 0:
                    visible += 1
                    if row_first == -1:
                        row_first = x
                    row_last = x
                elif (
                    line[base] | line[base + 1] | line[base + 2]
                    | line[base + 3] | line[base + 4] | line[base + 5]
                ):
                    dirty += 1

        if row_first != -1:
            if y < min_y:
                min_y = y
            if y > max_y:
                max_y = y
            if row_first < min_x:
                min_x = row_first
            if row_last > max_x:
                max_x = row_last

    bbox = (min_x, min_y, max_x, max_y) if visible > 0 else None
    return PngAuditResult(
        path=path_str, width=w, height=h, bit_depth=bd, color_type=ct,
        interlace=inter, is_rgba=True, corners=corners,
        dirty_zero_alpha=dirty, visible_pixels=visible, bbox=bbox,
    )


def collect_transparent_targets(repo_root: Path) -> Tuple[List[Path], List[str]]:
    """Collect all PNG files subject to strict transparent alpha verification."""
    targets: List[Path] = []
    errors: List[str] = []

    transparent_dir = repo_root / "03-blender-renders" / "transparent"
    if not transparent_dir.is_dir():
        errors.append("Missing required directory: 03-blender-renders/transparent/")
    else:
        t_pngs = sorted(transparent_dir.rglob("*.png"))
        if not t_pngs:
            errors.append("No PNG files found in 03-blender-renders/transparent/")
        targets.extend(t_pngs)

    ui_dir = repo_root / "07-ui-components"
    if not ui_dir.is_dir():
        errors.append("Missing required directory: 07-ui-components/")
    else:
        u_pngs = sorted(ui_dir.rglob("*.png"))
        if not u_pngs:
            errors.append("No PNG files found in 07-ui-components/")
        targets.extend(u_pngs)

    brand_dir = repo_root / "01-brand"
    if not brand_dir.is_dir():
        errors.append("Missing required directory: 01-brand/")
    else:
        for rel in sorted(TRANSPARENT_BRAND_EXACT):
            p = repo_root / rel
            if not p.is_file():
                errors.append(f"Missing required transparent brand PNG: {rel}")
            else:
                targets.append(p)
        logo_pngs = sorted(brand_dir.glob("logo-*-1024.png"))
        if not logo_pngs:
            errors.append("No logo-*-1024.png files found in 01-brand/")
        targets.extend(logo_pngs)

    # Deduplicate while preserving order
    seen: Set[Path] = set()
    unique: List[Path] = []
    for p in targets:
        rp = p.resolve()
        if rp not in seen:
            seen.add(rp)
            unique.append(p)
    return unique, errors


def check_transparent_pngs(
    repo_root: Path, workers: Optional[int] = None
) -> Tuple[Dict[str, PngAuditResult], List[str]]:
    targets, errors = collect_transparent_targets(repo_root)
    results_by_rel: Dict[str, PngAuditResult] = {}

    path_strs = [str(p) for p in targets]
    if len(path_strs) > 1 and (workers is None or workers > 1):
        max_workers = workers or min(os.cpu_count() or 4, len(path_strs))
        with concurrent.futures.ProcessPoolExecutor(max_workers=max_workers) as pool:
            audits = list(pool.map(audit_png_rgba, path_strs))
    else:
        audits = [audit_png_rgba(ps) for ps in path_strs]

    for p, res in zip(targets, audits):
        rel = p.relative_to(repo_root).as_posix()
        results_by_rel[rel] = res
        if res.error:
            errors.append(f"[ALPHA] {rel}: {res.error}")
            continue
        if not res.is_rgba:
            errors.append(
                f"[ALPHA] {rel}: non-RGBA PNG (color_type={res.color_type}, expected 6)"
            )
            continue
        opaque_corners = {k: v for k, v in res.corners.items() if v > 0}
        if opaque_corners:
            errors.append(
                f"[ALPHA] {rel}: opaque corner(s) detected {opaque_corners} (all corners must be alpha==0)"
            )
        if res.dirty_zero_alpha > 0:
            errors.append(
                f"[ALPHA] {rel}: dirtyZeroAlpha={res.dirty_zero_alpha} (must be 0; RGB must be 0,0,0 where alpha==0)"
            )
        if res.visible_pixels == 0 or res.bbox is None:
            errors.append(f"[ALPHA] {rel}: completely empty transparent image (0 visible pixels)")
            continue
        if rel.startswith("03-blender-renders/transparent/"):
            min_x, min_y, max_x, max_y = res.bbox
            w, h = res.width, res.height
            violations: List[str] = []
            if min_x < MARGIN_MIN_PX:
                violations.append(f"min_x={min_x} < {MARGIN_MIN_PX}")
            if min_y < MARGIN_MIN_PX:
                violations.append(f"min_y={min_y} < {MARGIN_MIN_PX}")
            if max_x > w - (MARGIN_MIN_PX + 1):
                violations.append(f"max_x={max_x} > {w - (MARGIN_MIN_PX + 1)} (w={w})")
            if max_y > h - (MARGIN_MIN_PX + 1):
                violations.append(f"max_y={max_y} > {h - (MARGIN_MIN_PX + 1)} (h={h})")
            if violations:
                errors.append(
                    f"[MARGIN] {rel}: cutout touches/crowds canvas boundary ({', '.join(violations)}; bbox={res.bbox}, size={w}x{h})"
                )

    return results_by_rel, errors


def _strip_code_preserving_lines(text: str) -> List[str]:
    """Blank out fenced code blocks and inline code spans while keeping line numbers."""
    lines = text.splitlines()
    out: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in lines:
        stripped = line.lstrip()
        if not in_fence:
            m = re.match(r"^(`{3,}|~{3,})", stripped)
            if m:
                in_fence = True
                fence_char = m.group(1)[0]
                fence_len = len(m.group(1))
                out.append("")
                continue
            # Remove inline code spans `...` (handles multi-backtick spans)
            cleaned = re.sub(r"(`+)(?:(?!\1).)*?\1", "", line)
            out.append(cleaned)
        else:
            if re.match(rf"^{re.escape(fence_char)}{{{fence_len},}}\s*$", stripped):
                in_fence = False
            out.append("")
    return out


def _normalize_md_target(raw_target: str) -> str:
    t = raw_target.strip()
    if t.startswith("<") and t.endswith(">"):
        t = t[1:-1].strip()
    else:
        # Strip optional markdown link title: path "title" or path 'title'
        m = re.match(r'^(\S+)(?:\s+["\'].*["\'])?$', t)
        if m:
            t = m.group(1)
    # Strip fragment and query string
    t = t.split("#", 1)[0].split("?", 1)[0].strip()
    return urllib.parse.unquote(t)


def _is_external_or_anchor(target: str) -> bool:
    if not target:
        return True
    low = target.lower()
    return (
        low.startswith("http://")
        or low.startswith("https://")
        or low.startswith("mailto:")
        or low.startswith("tel:")
        or low.startswith("data:")
        or low.startswith("javascript:")
        or low.startswith("#")
    )


def check_markdown_links(repo_root: Path) -> Tuple[int, List[str]]:
    errors: List[str] = []
    checked_links = 0

    md_files: List[Path] = []
    for rel in MARKDOWN_CHECK_FILES:
        p = repo_root / rel
        if not p.is_file():
            errors.append(f"[DOC] Missing required documentation file: {rel}")
        else:
            md_files.append(p)

    brief_dir = repo_root / "06-creator-brief"
    if brief_dir.is_dir():
        for p in sorted(brief_dir.glob("*.md")):
            md_files.append(p)

    md_link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    html_attr_re = re.compile(r"""(?:src|href)\s*=\s*(?:"([^"]+)"|'([^']+)')""", re.IGNORECASE)

    for md_path in md_files:
        rel_md = md_path.relative_to(repo_root).as_posix()
        raw_text = md_path.read_text(encoding="utf-8")

        # Stale X handle regression check
        for lineno, raw_line in enumerate(raw_text.splitlines(), 1):
            if "@GHSaiMo" in raw_line:
                errors.append(
                    f"[DOC] {rel_md}:{lineno}: stale handle '@GHSaiMo' found (official X handle is @MultigravityApp)"
                )

        cleaned_lines = _strip_code_preserving_lines(raw_text)
        base_dir = md_path.parent
        for lineno, line in enumerate(cleaned_lines, 1):
            raw_targets: List[str] = []
            for m in md_link_re.finditer(line):
                raw_targets.append(m.group(1))
            for m in html_attr_re.finditer(line):
                raw_targets.append(m.group(1) or m.group(2) or "")

            for rt in raw_targets:
                if _is_external_or_anchor(rt.strip()):
                    continue
                target = _normalize_md_target(rt)
                if _is_external_or_anchor(target):
                    continue
                checked_links += 1
                if target.startswith("/"):
                    resolved = (repo_root / target.lstrip("/")).resolve()
                else:
                    resolved = (base_dir / target).resolve()
                try:
                    resolved.relative_to(repo_root.resolve())
                except ValueError:
                    errors.append(
                        f"[LINK] {rel_md}:{lineno}: relative link escapes repo root -> '{rt}'"
                    )
                    continue
                if not resolved.exists():
                    errors.append(
                        f"[LINK] {rel_md}:{lineno}: broken local link/image -> '{rt}' (resolved: {resolved})"
                    )

    # Also check llms.txt exists and has no stale handle
    llms_path = repo_root / "llms.txt"
    if not llms_path.is_file():
        errors.append("[DOC] Missing required AI discovery manifest: llms.txt")
    else:
        llms_text = llms_path.read_text(encoding="utf-8")
        if "@GHSaiMo" in llms_text:
            errors.append("[DOC] llms.txt: stale handle '@GHSaiMo' found")

    return checked_links, errors


def check_catalog(
    repo_root: Path,
    png_audits: Dict[str, PngAuditResult],
) -> Tuple[int, List[str]]:
    errors: List[str] = []
    catalog_path = repo_root / "catalog.json"
    if not catalog_path.is_file():
        return 0, ["[CATALOG] Missing required file: catalog.json"]

    try:
        data = json.loads(catalog_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return 0, [f"[CATALOG] Invalid JSON in catalog.json: {exc}"]

    if not isinstance(data, dict) or not isinstance(data.get("assets"), list):
        return 0, ["[CATALOG] catalog.json must be a JSON object containing an 'assets' list"]

    assets = data["assets"]
    seen_paths: Set[str] = set()

    for idx, entry in enumerate(assets):
        if not isinstance(entry, dict):
            errors.append(f"[CATALOG] assets[{idx}] is not an object")
            continue
        rel = entry.get("path")
        if not isinstance(rel, str) or not rel:
            errors.append(f"[CATALOG] assets[{idx}] missing non-empty 'path'")
            continue
        if rel in seen_paths:
            errors.append(f"[CATALOG] Duplicate asset path in catalog.json: {rel}")
            continue
        seen_paths.add(rel)

        full_path = (repo_root / rel).resolve()
        try:
            full_path.relative_to(repo_root.resolve())
        except ValueError:
            errors.append(f"[CATALOG] Path escapes repo root: {rel}")
            continue
        if not full_path.is_file():
            errors.append(f"[CATALOG] Missing local file referenced in catalog.json: {rel}")
            continue

        actual_bytes = full_path.stat().st_size
        if entry.get("bytes") != actual_bytes:
            errors.append(
                f"[CATALOG] {rel}: bytes mismatch (catalog={entry.get('bytes')}, actual={actual_bytes})"
            )

        actual_sha = sha256_file(full_path)
        if entry.get("sha256") != actual_sha:
            errors.append(
                f"[CATALOG] {rel}: sha256 mismatch (catalog={entry.get('sha256')}, actual={actual_sha})"
            )

        expected_raw_url = f"{RAW_BASE_URL}{rel}"
        if entry.get("raw_url") != expected_raw_url:
            errors.append(
                f"[CATALOG] {rel}: raw_url mismatch (catalog={entry.get('raw_url')}, expected={expected_raw_url})"
            )

        ext = full_path.suffix.lower()
        if ext in (".png", ".jpg", ".jpeg", ".svg"):
            try:
                w, h = get_image_dimensions(full_path)
            except Exception as exc:
                errors.append(f"[CATALOG] {rel}: failed to read dimensions: {exc}")
                w, h = None, None
            if w is not None and entry.get("width") != w:
                errors.append(
                    f"[CATALOG] {rel}: width mismatch (catalog={entry.get('width')}, actual={w})"
                )
            if h is not None and entry.get("height") != h:
                errors.append(
                    f"[CATALOG] {rel}: height mismatch (catalog={entry.get('height')}, actual={h})"
                )

        if rel in png_audits:
            audit = png_audits[rel]
            if entry.get("has_alpha") is not True:
                errors.append(f"[CATALOG] {rel}: expected has_alpha=true for transparent PNG")
            if entry.get("dirty_zero_alpha") != audit.dirty_zero_alpha:
                errors.append(
                    f"[CATALOG] {rel}: dirty_zero_alpha mismatch (catalog={entry.get('dirty_zero_alpha')}, actual={audit.dirty_zero_alpha})"
                )

        for req_key in ("lang", "theme", "device", "tags"):
            if req_key not in entry:
                errors.append(f"[CATALOG] {rel}: missing required metadata key '{req_key}'")

    # Ensure every image file in the 5 asset directories is indexed in catalog.json
    for dir_name in CATALOG_IMAGE_DIRS:
        d = repo_root / dir_name
        if not d.is_dir():
            errors.append(f"[CATALOG] Missing expected asset directory: {dir_name}/")
            continue
        for p in sorted(d.rglob("*")):
            if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                rel = p.relative_to(repo_root).as_posix()
                if rel not in seen_paths:
                    errors.append(f"[CATALOG] Image file missing from catalog.json: {rel}")

    # Validate releases section exists and has non-empty bundle entries
    releases = data.get("releases")
    if not isinstance(releases, list) or not releases:
        errors.append("[CATALOG] catalog.json missing non-empty 'releases' list")
    else:
        rel_names = {r.get("name") for r in releases if isinstance(r, dict)}
        for expected_bundle in (
            "Multigravity-Blender-Rigs-v1.4.zip",
            "Multigravity-Media-Kit-ZH.zip",
            "Multigravity-Media-Kit-EN.zip",
        ):
            if expected_bundle not in rel_names:
                errors.append(
                    f"[CATALOG] Expected release bundle missing from catalog.json['releases']: {expected_bundle}"
                )

    return len(assets), errors


def check_forbidden_binaries(repo_root: Path) -> List[str]:
    errors: List[str] = []
    found: Set[str] = set()

    # 1. Walk working tree (excluding .git)
    for root, dirs, files in os.walk(repo_root):
        dirs[:] = [d for d in dirs if d != ".git"]
        for fname in files:
            p = Path(root) / fname
            if p.suffix.lower() in FORBIDDEN_EXTS:
                rel = p.relative_to(repo_root).as_posix()
                found.add(rel)

    # 2. Check git index (tracked files)
    if (repo_root / ".git").exists():
        try:
            proc = subprocess.run(
                ["git", "-C", str(repo_root), "ls-files"],
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode == 0:
                for line in proc.stdout.splitlines():
                    rel = line.strip()
                    if rel and Path(rel).suffix.lower() in FORBIDDEN_EXTS:
                        found.add(rel)
        except OSError:
            pass

    for rel in sorted(found):
        errors.append(
            f"[BINARY] Forbidden large binary in git working tree/index: {rel} "
            f"(host .blend/.glb/.mp4/.zip in GitHub Releases instead)"
        )
    return errors


def run_single_png_check(png_path: Path, require_margin: int) -> int:
    res = audit_png_rgba(str(png_path))
    errs: List[str] = []
    if res.error:
        errs.append(res.error)
    else:
        opaque = {k: v for k, v in res.corners.items() if v > 0}
        if opaque:
            errs.append(f"opaque corners={opaque}")
        if res.dirty_zero_alpha > 0:
            errs.append(f"dirtyZeroAlpha={res.dirty_zero_alpha}")
        if res.visible_pixels == 0 or res.bbox is None:
            errs.append("0 visible pixels")
        elif require_margin > 0:
            min_x, min_y, max_x, max_y = res.bbox
            if (
                min_x < require_margin
                or min_y < require_margin
                or max_x > res.width - (require_margin + 1)
                or max_y > res.height - (require_margin + 1)
            ):
                errs.append(
                    f"margin violation (<{require_margin}px): bbox={res.bbox}, size={res.width}x{res.height}"
                )
    print(json.dumps(asdict(res), indent=2))
    if errs:
        print("FAIL:", "; ".join(errs), file=sys.stderr)
        return 1
    print("PASS: clean RGBA alpha")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Multigravity Media Kit hard QA & asset verification gate."
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to multigravity-media-kit repo root (default: parent of scripts/).",
    )
    parser.add_argument(
        "--skip-catalog",
        action="store_true",
        help="Skip catalog.json validation (debugging only; full gate runs by default).",
    )
    parser.add_argument(
        "--check-png",
        type=Path,
        help="Audit a single PNG file for clean RGBA alpha and exit.",
    )
    parser.add_argument(
        "--require-margin",
        type=int,
        default=0,
        help="Used with --check-png: require >= N px transparent margin on all 4 sides.",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=None,
        help="Worker processes for parallel PNG decoding.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON summary.",
    )
    args = parser.parse_args(argv)

    if args.check_png is not None:
        return run_single_png_check(args.check_png, args.require_margin)

    repo_root = args.repo.resolve()
    all_errors: List[str] = []

    png_audits, alpha_errors = check_transparent_pngs(repo_root, workers=args.workers)
    all_errors.extend(alpha_errors)

    checked_links, link_errors = check_markdown_links(repo_root)
    all_errors.extend(link_errors)

    catalog_count = 0
    catalog_errors: List[str] = []
    if not args.skip_catalog:
        catalog_count, catalog_errors = check_catalog(repo_root, png_audits)
        all_errors.extend(catalog_errors)

    binary_errors = check_forbidden_binaries(repo_root)
    all_errors.extend(binary_errors)

    summary = {
        "ok": len(all_errors) == 0,
        "repo": str(repo_root),
        "transparent_pngs_checked": len(png_audits),
        "dirty_zero_alpha_total": sum(r.dirty_zero_alpha for r in png_audits.values()),
        "markdown_links_checked": checked_links,
        "catalog_assets_verified": catalog_count,
        "error_count": len(all_errors),
        "errors": all_errors,
    }

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        status = "PASS" if summary["ok"] else "FAIL"
        print(f"=== Multigravity Media Kit QA Gate: {status} ===")
        print(
            f"  Transparent PNGs checked : {summary['transparent_pngs_checked']} "
            f"(total dirtyZeroAlpha={summary['dirty_zero_alpha_total']})"
        )
        print(f"  Markdown local links     : {summary['markdown_links_checked']}")
        if not args.skip_catalog:
            print(f"  catalog.json assets      : {summary['catalog_assets_verified']}")
        else:
            print("  catalog.json assets      : SKIPPED (--skip-catalog)")
        print(f"  Forbidden binaries check : {'clean' if not binary_errors else f'{len(binary_errors)} violation(s)'}")
        if all_errors:
            print(f"\nFAILURES ({len(all_errors)}):")
            for err in all_errors:
                print(f"  - {err}")
        else:
            print("\nAll 4 QA gates passed with 0 errors.")

    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
