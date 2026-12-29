#!/usr/bin/env python3
"""
Multigravity Cross-Platform Blender Device Renderer (CLI)
=========================================================

Render custom screenshots onto Multigravity 3D device rigs (.blend or .glb)
in Keynote Dark Studio, Porcelain Light Studio, or Clean Transparent Alpha
mode — with automatic GPU backend selection (OPTIX -> CUDA -> METAL -> HIP -> CPU),
automatic Glare compositor bypass for clean light/alpha renders, exact
perspective framing, zero dirty alpha-0 RGB pixels, and optional tight-crop.

Usage:
  blender -b --python scripts/render_device.py -- \\
      --input multigravity-iphone-hero.blend \\
      --screen path/to/screenshot.png \\
      --style alpha --tight-crop --pad 32 \\
      --out out/iphone-alpha.png

  blender -b --python scripts/render_device.py -- \\
      --input multigravity-lineup-4devices.glb \\
      --screen-map MGY_Screen_iPad=ipad.png \\
      --screen-map MGY_Screen_iPhone=iphone.png \\
      --style light --angle right --samples 64 --res 1920x1080 \\
      --out out/pair-light.png

Works on Blender 4.x (.glb) and Blender 5.x (.blend / .glb) on macOS,
Windows, and Linux with zero hardcoded paths and zero third-party pip packages.
"""

from __future__ import annotations

import argparse
import math
import os
import struct
import sys
import zlib


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="blender -b --python scripts/render_device.py --",
        description="Render custom screenshots onto Multigravity .blend or .glb 3D rigs.",
    )
    parser.add_argument(
        "--input",
        required=False,
        default="",
        help="Path to .blend or .glb/.gltf file. Optional if Blender already opened a .blend.",
    )
    parser.add_argument(
        "--screen",
        default="",
        help="Path to primary screen image (auto-matches the active device screen material).",
    )
    parser.add_argument(
        "--screen-map",
        action="append",
        default=[],
        metavar="MATERIAL_OR_SLOT=PATH",
        help=(
            "Map a specific screen material or device alias (macbook, ipad, iphone, watch, "
            "or exact material name like MGY_Screen_iPhone) to an image path. Repeatable."
        ),
    )
    parser.add_argument(
        "--device",
        default="",
        help="Optional device root name or alias to isolate (e.g. iphone, ipad, watch, macbook).",
    )
    parser.add_argument(
        "--style",
        choices=["dark", "light", "alpha"],
        default="alpha",
        help="Lighting & background style: dark (Keynote dark), light (porcelain #E8ECF2), or alpha (transparent PNG).",
    )
    parser.add_argument(
        "--tone",
        choices=["auto", "dark", "light"],
        default="auto",
        help="Screen/studio tone calibration in alpha mode (default: auto-detected from screen luminance).",
    )
    parser.add_argument(
        "--engine",
        choices=["cycles", "eevee"],
        default="cycles",
        help="Render engine: cycles (ray-traced, default) or eevee (fast raster).",
    )
    parser.add_argument(
        "--samples",
        type=int,
        default=64,
        help="Render samples (default: 64).",
    )
    parser.add_argument(
        "--res",
        default="1920x1080",
        help="Output resolution as WxH (default: 1920x1080).",
    )
    parser.add_argument(
        "--angle",
        choices=["front", "left", "right"],
        default="front",
        help="Hero viewing angle: front (default), left (-18 deg yaw), right (+18 deg yaw).",
    )
    parser.add_argument(
        "--fill",
        type=float,
        default=0.82,
        help="Target viewport framing fill ratio 0.3..0.95 (default: 0.82).",
    )
    parser.add_argument(
        "--lens",
        type=float,
        default=0.0,
        help="Optional camera focal length in mm (0 = preserve rig lens or auto 68mm).",
    )
    parser.add_argument(
        "--tight-crop",
        action="store_true",
        help="Tight-crop transparent PNG to non-zero alpha bounding box plus --pad margin.",
    )
    parser.add_argument(
        "--pad",
        type=int,
        default=32,
        help="Transparent safety padding in pixels on all 4 sides when --tight-crop is enabled (default: 32).",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Output image file path (.png or .jpg/.jpeg).",
    )
    return parser.parse_args(argv)


# ---------------------------------------------------------------------------
# Pure-Python stdlib PNG reader/writer (zero Pillow dependency; numpy-fast)
# ---------------------------------------------------------------------------

_PNG_SIG = b"\x89PNG\r\n\x1a\n"


def _paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def _read_png_rgba(path: str) -> tuple[int, int, bytearray]:
    """Decode an 8-bit RGBA PNG into (width, height, raw_rgba_bytes)."""
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != _PNG_SIG:
        raise ValueError(f"Not a valid PNG file: {path}")

    pos = 8
    width = height = bit_depth = color_type = 0
    idat_parts: list[bytes] = []
    while pos < len(data):
        length = struct.unpack(">I", data[pos : pos + 4])[0]
        ctype = data[pos + 4 : pos + 8]
        chunk = data[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, _, _, interlace = struct.unpack(">IIBBBBB", chunk)
            if interlace != 0:
                raise ValueError("Interlaced PNG is not supported for alpha post-processing.")
            if bit_depth != 8 or color_type != 6:
                raise ValueError(f"Expected 8-bit RGBA PNG (depth=8, type=6), got depth={bit_depth}, type={color_type}")
        elif ctype == b"IDAT":
            idat_parts.append(chunk)
        elif ctype == b"IEND":
            break

    raw = zlib.decompress(b"".join(idat_parts))
    bpp = 4
    stride = width * bpp
    out = bytearray(height * stride)
    prev_row = bytearray(stride)
    mv = memoryview(raw)
    for y in range(height):
        row_start = y * (stride + 1)
        ft = raw[row_start]
        row = bytearray(mv[row_start + 1 : row_start + 1 + stride])
        if ft == 1:
            for x in range(bpp, stride):
                row[x] = (row[x] + row[x - bpp]) & 0xFF
        elif ft == 2:
            for x in range(stride):
                row[x] = (row[x] + prev_row[x]) & 0xFF
        elif ft == 3:
            for x in range(stride):
                left = row[x - bpp] if x >= bpp else 0
                row[x] = (row[x] + ((left + prev_row[x]) >> 1)) & 0xFF
        elif ft == 4:
            for x in range(stride):
                a = row[x - bpp] if x >= bpp else 0
                b = prev_row[x]
                c = prev_row[x - bpp] if x >= bpp else 0
                row[x] = (row[x] + _paeth(a, b, c)) & 0xFF
        elif ft != 0:
            raise ValueError(f"Unsupported PNG filter {ft}")
        out[y * stride : (y + 1) * stride] = row
        prev_row = row
    return width, height, out


def _png_chunk(ctype: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(ctype)
    crc = zlib.crc32(payload, crc) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + ctype + payload + struct.pack(">I", crc)


def _write_png_rgba(path: str, width: int, height: int, rgba_bytes: bytes | bytearray) -> None:
    """Write a lossless 8-bit RGBA PNG using Sub/None scanlines."""
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    stride = width * 4
    try:
        import numpy as np

        arr = np.frombuffer(rgba_bytes, dtype=np.uint8).reshape((height, stride))
        # PNG Sub filter (type 1) gives strong compression on clean device renders
        filtered = np.empty((height, stride + 1), dtype=np.uint8)
        filtered[:, 0] = 1
        filtered[:, 1:5] = arr[:, :4]
        filtered[:, 5:] = (arr[:, 4:].astype(np.int16) - arr[:, :-4].astype(np.int16)) & 0xFF
        compressed = zlib.compress(filtered.tobytes(), level=6)
    except ImportError:
        rows = bytearray()
        mv = memoryview(rgba_bytes)
        for y in range(height):
            rows.append(0)
            rows.extend(mv[y * stride : (y + 1) * stride])
        compressed = zlib.compress(bytes(rows), level=6)

    with open(path, "wb") as f:
        f.write(_PNG_SIG)
        f.write(_png_chunk(b"IHDR", ihdr))
        f.write(_png_chunk(b"IDAT", compressed))
        f.write(_png_chunk(b"IEND", b""))


def clean_and_crop_alpha_png(path: str, tight_crop: bool = False, pad: int = 32) -> dict:
    """Zero RGB on every alpha==0 pixel and optionally tight-crop with exact transparent padding."""
    w, h, buf = _read_png_rgba(path)
    out_w, out_h = w, h
    bbox = None
    try:
        import numpy as np

        arr = np.frombuffer(buf, dtype=np.uint8).reshape((h, w, 4)).copy()
        zero_mask = arr[:, :, 3] == 0
        dirty_before = int(
            np.count_nonzero(zero_mask & ((arr[:, :, 0] > 0) | (arr[:, :, 1] > 0) | (arr[:, :, 2] > 0)))
        )
        arr[zero_mask] = 0

        if tight_crop:
            nz_y, nz_x = np.nonzero(arr[:, :, 3] > 0)
            if len(nz_x) > 0:
                x0, x1 = int(nz_x.min()), int(nz_x.max())
                y0, y1 = int(nz_y.min()), int(nz_y.max())
                bbox = (x0, y0, x1, y1)
                crop = arr[y0 : y1 + 1, x0 : x1 + 1]
                ch, cw = crop.shape[:2]
                pad = max(0, int(pad))
                canvas = np.zeros((ch + 2 * pad, cw + 2 * pad, 4), dtype=np.uint8)
                canvas[pad : pad + ch, pad : pad + cw] = crop
                arr = canvas
                out_h, out_w = arr.shape[:2]

        out_bytes = arr.tobytes()
    except ImportError:
        dirty_before = 0
        min_x, min_y, max_x, max_y = w, h, -1, -1
        for y in range(h):
            row_off = y * w * 4
            for x in range(w):
                idx = row_off + x * 4
                if buf[idx + 3] == 0:
                    if buf[idx] or buf[idx + 1] or buf[idx + 2]:
                        dirty_before += 1
                        buf[idx] = 0
                        buf[idx + 1] = 0
                        buf[idx + 2] = 0
                else:
                    if x < min_x:
                        min_x = x
                    if x > max_x:
                        max_x = x
                    if y < min_y:
                        min_y = y
                    if y > max_y:
                        max_y = y
        if tight_crop and max_x >= min_x:
            bbox = (min_x, min_y, max_x, max_y)
            cw = max_x - min_x + 1
            ch = max_y - min_y + 1
            pad = max(0, int(pad))
            out_w = cw + 2 * pad
            out_h = ch + 2 * pad
            canvas = bytearray(out_w * out_h * 4)
            for ry in range(ch):
                src = ((min_y + ry) * w + min_x) * 4
                dst = ((pad + ry) * out_w + pad) * 4
                canvas[dst : dst + cw * 4] = buf[src : src + cw * 4]
            out_bytes = canvas
        else:
            out_bytes = buf

    _write_png_rgba(path, out_w, out_h, out_bytes)
    return {
        "orig_size": (w, h),
        "final_size": (out_w, out_h),
        "dirty_zero_alpha_cleaned": dirty_before,
        "source_bbox": bbox,
    }


def estimate_screen_tone(img_paths: list[str]) -> str:
    """Auto-detect whether provided screen screenshots are light-mode or dark-mode."""
    import bpy

    samples = []
    for p in img_paths:
        if not p or not os.path.isfile(p):
            continue
        try:
            img = bpy.data.images.load(p, check_existing=True)
            total = len(img.pixels)
            if total < 16:
                continue
            try:
                import numpy as np

                arr = np.empty(total, dtype=np.float32)
                img.pixels.foreach_get(arr)
                rgba = arr.reshape((-1, 4))
                step = max(1, len(rgba) // 4000)
                sub = rgba[::step]
                lum = 0.2126 * sub[:, 0] + 0.7152 * sub[:, 1] + 0.0722 * sub[:, 2]
                samples.append(float(lum.mean()))
            except ImportError:
                px = list(img.pixels)
                step = max(4, (total // 4 // 2000) * 4)
                lum_sum = 0.0
                cnt = 0
                for i in range(0, total, step):
                    lum_sum += 0.2126 * px[i] + 0.7152 * px[i + 1] + 0.0722 * px[i + 2]
                    cnt += 1
                if cnt > 0:
                    samples.append(lum_sum / cnt)
        except Exception:
            continue
    if not samples:
        return "dark"
    return "light" if (sum(samples) / len(samples)) > 0.52 else "dark"


# ---------------------------------------------------------------------------
# Blender scene helpers
# ---------------------------------------------------------------------------

DEVICE_ALIASES = {
    "macbook": ("MGY_MacBook", "AGY", "MacBook", "Laptop"),
    "ipad": ("MGY_iPad", "iPad"),
    "iphone": ("MGY_iPhone", "preview", "iPhone"),
    "watch": ("MGY_Watch", "Apple Watch", "Watch | orbit", "Watch"),
}

MATERIAL_ALIASES = {
    "macbook": ("MGY_Screen_MacBook", "OLED agy-preview", "MacBook"),
    "ipad": ("MGY_Screen_iPad", "OLED paper", "iPad"),
    "iphone": ("MGY_Screen_iPhone", "OLED preview", "iPhone"),
    "watch": ("MGY_Screen_Watch", "Always on | native glass", "Watch"),
}

STUDIO_BG_NAMES = (
    "MGY_Backdrop",
    "MGY_Wavefront",
    "Infinity",
    "Studio floor",
    "Wavefront",
    "Cyc",
    "Porcelain_Cyc",
)

STUDIO_BG_PREFIXES = ("Harmonic", "Signal", "MGY_Studio_")


def disable_compositor(scene) -> None:
    """Disable compositor & Glare node groups across Blender 4.x and 5.x."""
    scene.render.use_compositing = False
    if hasattr(scene, "use_nodes"):
        try:
            scene.use_nodes = False
        except Exception:
            pass
    if hasattr(scene, "compositing_node_group"):
        try:
            scene.compositing_node_group = None
        except Exception:
            pass


def configure_compute_backend(scene, engine: str, samples: int) -> str:
    """Configure Cycles (OPTIX -> CUDA -> METAL -> HIP -> CPU) or EEVEE across Blender 4.x/5.x."""
    if engine == "eevee":
        for candidate in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
            try:
                scene.render.engine = candidate
                break
            except Exception:
                continue
        if hasattr(scene, "eevee"):
            if hasattr(scene.eevee, "taa_render_samples"):
                scene.eevee.taa_render_samples = samples
        return scene.render.engine

    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    try:
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass

    backend_chosen = "CPU"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for dev_type in ("OPTIX", "CUDA", "METAL", "HIP"):
            try:
                prefs.compute_device_type = dev_type
                prefs.get_devices()
                matching = [d for d in prefs.devices if d.type == dev_type]
                if matching:
                    for d in prefs.devices:
                        d.use = d.type == dev_type
                    scene.cycles.device = "GPU"
                    backend_chosen = dev_type
                    break
            except Exception:
                continue
        if backend_chosen == "CPU":
            try:
                prefs.compute_device_type = "NONE"
            except Exception:
                pass
            scene.cycles.device = "CPU"
    except Exception:
        scene.cycles.device = "CPU"

    return f"CYCLES/{backend_chosen}"


def set_tree_hide(obj, hide: bool) -> None:
    if obj is None:
        return
    obj.hide_render = hide
    obj.hide_viewport = hide
    for ch in obj.children:
        set_tree_hide(ch, hide)


def is_background_obj(obj) -> bool:
    cur = obj
    while cur is not None:
        if cur.name in STUDIO_BG_NAMES or cur.name.startswith(STUDIO_BG_PREFIXES):
            return True
        cur = cur.parent
    return False


def find_device_root(name_or_alias: str):
    import bpy

    if not name_or_alias:
        return None
    exact = bpy.data.objects.get(name_or_alias)
    if exact:
        return exact
    key = name_or_alias.strip().lower()
    for candidate in DEVICE_ALIASES.get(key, ()):
        obj = bpy.data.objects.get(candidate)
        if obj:
            return obj
    for obj in bpy.data.objects:
        if key in obj.name.lower() and not is_background_obj(obj):
            # Walk up to top-level parent
            cur = obj
            while cur.parent is not None:
                cur = cur.parent
            return cur
    return None


RENDERABLE_GEOM_TYPES = ("MESH", "CURVE", "SURFACE", "META", "FONT")


def find_hero_meshes() -> list:
    import bpy

    meshes = []
    for o in bpy.data.objects:
        if o.type not in RENDERABLE_GEOM_TYPES or o.hide_render:
            continue
        if not is_background_obj(o):
            meshes.append(o)
    return meshes


def is_screen_material(mat) -> bool:
    if not mat or not mat.use_nodes or not mat.node_tree:
        return False
    lname = mat.name.lower()
    if any(k in lname for k in ("mgy_screen", "oled", "always on", "screen", "display")):
        return True
    # Fallback: emissive material with an image texture
    has_tex = any(n.type == "TEX_IMAGE" for n in mat.node_tree.nodes)
    has_em = any(n.type == "EMISSION" for n in mat.node_tree.nodes)
    if has_tex and has_em:
        return True
    for n in mat.node_tree.nodes:
        if n.type == "BSDF_PRINCIPLED":
            em_in = n.inputs.get("Emission Color") or n.inputs.get("Emission")
            if em_in and em_in.is_linked and has_tex:
                return True
    return False


def resolve_material(spec: str, active_meshes: list):
    import bpy

    # 1. Exact material name
    mat = bpy.data.materials.get(spec)
    if mat:
        return mat

    # 2. Alias lookup
    key = spec.strip().lower()
    for cand in MATERIAL_ALIASES.get(key, ()):
        m = bpy.data.materials.get(cand)
        if m:
            return m

    # 3. Substring match on materials used by active meshes
    active_mats = []
    seen = set()
    for o in active_meshes:
        for slot in o.material_slots:
            if slot.material and slot.material.name not in seen:
                seen.add(slot.material.name)
                active_mats.append(slot.material)

    for m in active_mats:
        if key in m.name.lower():
            return m

    # 4. Substring match on all materials
    for m in bpy.data.materials:
        if key in m.name.lower():
            return m

    raise RuntimeError(
        f"Screen material '{spec}' not found. Available screen materials: "
        + ", ".join(m.name for m in active_mats if is_screen_material(m))
    )


def apply_screen_texture(mat, img_path: str, is_light_tone: bool) -> None:
    """Swap screen texture cleanly on both native .blend Emission rigs and imported .glb Principled rigs."""
    import bpy

    if not os.path.isfile(img_path):
        raise FileNotFoundError(f"Screen image not found: {img_path}")

    img = bpy.data.images.load(os.path.abspath(img_path), check_existing=True)
    try:
        img.colorspace_settings.name = "sRGB"
    except Exception:
        pass

    mat.use_nodes = True
    nt = mat.node_tree

    # Prefer named MGY_Screen_Tex if present, else first TEX_IMAGE
    tex = nt.nodes.get("MGY_Screen_Tex")
    if tex is None or tex.type != "TEX_IMAGE":
        tex = next((n for n in nt.nodes if n.type == "TEX_IMAGE"), None)
    if tex is None:
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.name = "MGY_Screen_Tex"
    tex.image = img

    em_strength = 1.04 if is_light_tone else 1.25
    glossy_val = 0.035 if is_light_tone else 0.75

    em_node = next((n for n in nt.nodes if n.type == "EMISSION"), None)
    principled = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)

    if em_node is not None:
        # Cleanly wire tex directly into Emission Color (bypasses any legacy Mix RGB chains)
        for l in list(nt.links):
            if l.to_node == em_node and l.to_socket.name == "Color":
                nt.links.remove(l)
        nt.links.new(tex.outputs["Color"], em_node.inputs["Color"])
        em_node.inputs["Strength"].default_value = em_strength
        for n in nt.nodes:
            if n.type == "BSDF_GLOSSY":
                n.inputs["Color"].default_value = (glossy_val, glossy_val, glossy_val, 1.0)
                if is_light_tone:
                    n.inputs["Roughness"].default_value = 0.06
            elif n.type == "FRESNEL" and is_light_tone:
                n.inputs["IOR"].default_value = 1.45
    elif principled is not None:
        # glTF 2.0 imported Principled BSDF screen
        em_sock = principled.inputs.get("Emission Color") or principled.inputs.get("Emission")
        if em_sock is not None:
            for l in list(nt.links):
                if l.to_node == principled and l.to_socket == em_sock:
                    nt.links.remove(l)
            nt.links.new(tex.outputs["Color"], em_sock)
        if "Emission Strength" in principled.inputs:
            principled.inputs["Emission Strength"].default_value = em_strength
        # Keep Base Color dark so ambient/key lights don't wash out emissive OLED UI
        base_sock = principled.inputs.get("Base Color")
        if base_sock is not None:
            for l in list(nt.links):
                if l.to_node == principled and l.to_socket == base_sock:
                    nt.links.remove(l)
            base_sock.default_value = (0.01, 0.01, 0.01, 1.0)
        if "Roughness" in principled.inputs:
            principled.inputs["Roughness"].default_value = 0.06 if is_light_tone else 0.08
        spec_sock = principled.inputs.get("Specular IOR Level") or principled.inputs.get("Specular")
        if spec_sock is not None:
            spec_sock.default_value = 0.06 if is_light_tone else 0.35
    else:
        # Create clean minimal Emission shader
        out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
        if out is None:
            out = nt.nodes.new("ShaderNodeOutputMaterial")
        em_node = nt.nodes.new("ShaderNodeEmission")
        em_node.inputs["Strength"].default_value = em_strength
        nt.links.new(tex.outputs["Color"], em_node.inputs["Color"])
        nt.links.new(em_node.outputs["Emission"], out.inputs["Surface"])


def detect_screen_orientation(meshes: list):
    """Detect (forward_axis, up_axis) from screen polygon normals or mesh bounds."""
    from mathutils import Vector

    deps = bpy.context.evaluated_depsgraph_get()
    normal_sum = Vector((0.0, 0.0, 0.0))
    for o in meshes:
        if o.type != "MESH":
            continue
        screen_slots = {i for i, sl in enumerate(o.material_slots) if is_screen_material(sl.material)}
        if not screen_slots:
            continue
        eo = o.evaluated_get(deps)
        rot_mat = eo.matrix_world.to_3x3().normalized()
        for poly in eo.data.polygons:
            if poly.material_index in screen_slots:
                normal_sum += (rot_mat @ poly.normal) * poly.area

    if normal_sum.length > 1e-4:
        n = normal_sum.normalized()
        # Multigravity .blend/.glb rigs stand in XY plane with screen facing +Z (up = +Y)
        if abs(n.z) >= max(abs(n.x), abs(n.y)):
            fwd = Vector((0.0, 0.0, 1.0 if n.z >= 0 else -1.0))
            up = Vector((0.0, 1.0, 0.0))
            return fwd, up
        # Standard Z-up Blender models face -Y or +Y (up = +Z)
        if abs(n.y) >= abs(n.x):
            fwd = Vector((0.0, 1.0 if n.y >= 0 else -1.0, 0.0))
            up = Vector((0.0, 0.0, 1.0))
            return fwd, up
        fwd = Vector((1.0 if n.x >= 0 else -1.0, 0.0, 0.0))
        up = Vector((0.0, 0.0, 1.0))
        return fwd, up

    return Vector((0.0, 0.0, 1.0)), Vector((0.0, 1.0, 0.0))


def collect_mesh_world_points(meshes: list) -> list:
    from mathutils import Vector

    deps = bpy.context.evaluated_depsgraph_get()
    pts = []
    for o in meshes:
        eo = o.evaluated_get(deps)
        mw = eo.matrix_world
        if eo.type == "MESH" and eo.data and len(eo.data.vertices) > 0:
            verts = eo.data.vertices
            step = max(1, len(verts) // 1500)
            for i in range(0, len(verts), step):
                pts.append(mw @ verts[i].co)
        else:
            for c in eo.bound_box:
                pts.append(mw @ Vector(c))
    return pts


def frame_camera_on_meshes(
    cam,
    meshes: list,
    fwd,
    up,
    yaw_deg: float = 0.0,
    fill_ratio: float = 0.82,
    lens: float = 68.0,
) -> tuple:
    """Place camera along rotated viewing direction and solve exact perspective framing."""
    import bpy
    from mathutils import Matrix, Vector

    bpy.context.view_layer.update()
    pts = collect_mesh_world_points(meshes)
    if not pts:
        raise RuntimeError("No visible meshes found to frame camera.")

    # Rotate camera direction around `up` axis by yaw_deg
    rot_yaw = Matrix.Rotation(math.radians(yaw_deg), 3, up)
    view_dir = (rot_yaw @ fwd).normalized()  # From subject toward camera
    right = up.cross(view_dir).normalized()
    true_up = view_dir.cross(right).normalized()

    # Camera rotation matrix: local +X=right, +Y=true_up, +Z=view_dir (camera looks along -Z)
    cam_rot = Matrix((right, true_up, view_dir)).transposed().to_euler()

    s = bpy.context.scene
    aspect = s.render.resolution_x / float(s.render.resolution_y)
    cam.data.lens = lens
    cam.data.shift_x = 0.0
    cam.data.shift_y = 0.0
    cam.data.sensor_fit = "AUTO"
    sw = cam.data.sensor_width
    sh = sw / aspect if aspect >= 1.0 else cam.data.sensor_width
    if aspect < 1.0:
        sw = sh * aspect
    hx = sw / (2.0 * lens)
    hy = sh / (2.0 * lens)

    # Project points into camera basis (r, u, d)
    proj = [(p.dot(right), p.dot(true_up), p.dot(view_dir)) for p in pts]
    rs = [t[0] for t in proj]
    us = [t[1] for t in proj]
    ds = [t[2] for t in proj]

    cr = (min(rs) + max(rs)) * 0.5
    cu = (min(us) + max(us)) * 0.5
    d_front = max(ds)
    d_avg = (min(ds) + max(ds)) * 0.5
    w = max(rs) - min(rs)
    h = max(us) - min(us)
    cd = d_front + max(w / (2.0 * fill_ratio * hx), h / (2.0 * fill_ratio * hy), 1.0)

    for _ in range(14):
        nu = [(r - cr) / (max(cd - d, 1e-4) * hx) for (r, u, d) in proj]
        nv = [(u - cu) / (max(cd - d, 1e-4) * hy) for (r, u, d) in proj]
        u_mid = (min(nu) + max(nu)) * 0.5
        v_mid = (min(nv) + max(nv)) * 0.5
        cr += u_mid * max(cd - d_avg, 1e-3) * hx * 0.85
        cu += v_mid * max(cd - d_avg, 1e-3) * hy * 0.85
        span = max((max(nu) - min(nu)) * 0.5 / fill_ratio, (max(nv) - min(nv)) * 0.5 / fill_ratio)
        cd = d_front + max(cd - d_front, 0.1) * span

    cam.location = right * cr + true_up * cu + view_dir * cd
    cam.rotation_euler = cam_rot
    cam.data.clip_start = max(0.01, min(0.1, (cd - d_front) * 0.01))
    cam.data.clip_end = max(cam.data.clip_end, (cd - min(ds)) * 10.0, 500.0)
    return (min(rs), max(rs)), (min(us), max(us)), (min(ds), max(ds)), right, true_up, view_dir


def build_studio_environment(
    scene,
    style: str,
    is_light_tone: bool,
    bounds_info: tuple,
    has_existing_lights: bool,
    is_glb_import: bool,
) -> None:
    """Create or switch lighting & backdrop for dark, light, or alpha styles."""
    import bmesh
    import bpy
    from mathutils import Matrix, Vector

    (r_min, r_max), (u_min, u_max), (d_min, d_max), right, up, view_dir = bounds_info
    center = right * ((r_min + r_max) * 0.5) + up * ((u_min + u_max) * 0.5) + view_dir * ((d_min + d_max) * 0.5)
    span = max(r_max - r_min, u_max - u_min, d_max - d_min, 1.0)

    def add_area_light(col, name, offset_r_u_d, energy_scale, size_scale, color=(1.0, 1.0, 1.0)):
        ld = bpy.data.lights.new(name, type="AREA")
        # Inverse-square scaling with subject span so lighting works identically on cm or meter rigs
        ld.energy = energy_scale * (span * span)
        ld.size = size_scale * span
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = center + right * (offset_r_u_d[0] * span) + up * (offset_r_u_d[1] * span) + view_dir * (offset_r_u_d[2] * span)
        direction = (center - lo.location).normalized()
        lo.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        col.objects.link(lo)
        return lo

    def add_cyclorama(col, name, base_color, roughness, spec_level):
        mat = bpy.data.materials.new(name + "_Mat")
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        if "Specular IOR Level" in bsdf.inputs:
            bsdf.inputs["Specular IOR Level"].default_value = spec_level
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

        mesh = bpy.data.meshes.new(name + "_Mesh")
        bm = bmesh.new()
        floor_u = u_min - 0.004 * span
        back_d = d_min - 0.9 * span
        radius = 1.6 * span
        front_d = d_max + 4.0 * span
        top_u = u_max + 5.0 * span
        half_w = 10.0 * span

        profile_ud = [(floor_u, front_d), (floor_u, back_d)]
        for i in range(1, 17):
            a = (math.pi / 2.0) * (i / 16.0)
            profile_ud.append((floor_u + radius * (1.0 - math.cos(a)), back_d - radius * math.sin(a)))
        profile_ud.append((top_u, back_d - radius))

        r_mid = (r_min + r_max) * 0.5
        prev = None
        for u_val, d_val in profile_ud:
            p1 = right * (r_mid - half_w) + up * u_val + view_dir * d_val
            p2 = right * (r_mid + half_w) + up * u_val + view_dir * d_val
            v1 = bm.verts.new(p1)
            v2 = bm.verts.new(p2)
            if prev is not None:
                bm.faces.new((prev[0], prev[1], v2, v1))
            prev = (v1, v2)
        bm.to_mesh(mesh)
        bm.free()
        for poly in mesh.polygons:
            poly.use_smooth = True
        obj = bpy.data.objects.new(name, mesh)
        obj.data.materials.append(mat)
        col.objects.link(obj)
        return obj

    col = bpy.data.collections.new("MGY_AutoStudio")
    scene.collection.children.link(col)

    if style == "light" or (style == "alpha" and is_light_tone):
        # Hide dark studio backdrops & dark lights
        for o in bpy.data.objects:
            if is_background_obj(o) or (o.type == "LIGHT" and not o.name.startswith("MGY_Studio_")):
                o.hide_render = True
        # Calibrated Porcelain Light Studio (Standard view transform for pure #FFFFFF UI)
        scene.view_settings.view_transform = "Standard"
        try:
            scene.view_settings.look = "None"
        except Exception:
            pass
        scene.view_settings.exposure = 0.0
        scene.view_settings.gamma = 1.0

        w = bpy.data.worlds.new("MGY_PorcelainWorld")
        w.use_nodes = True
        wnt = w.node_tree
        wnt.nodes.clear()
        wout = wnt.nodes.new("ShaderNodeOutputWorld")
        wbg = wnt.nodes.new("ShaderNodeBackground")
        wbg.inputs[0].default_value = (0.83, 0.86, 0.91, 1.0)
        wbg.inputs[1].default_value = 0.54
        wnt.links.new(wbg.outputs["Background"], wout.inputs["Surface"])
        scene.world = w

        add_area_light(col, "MGY_Studio_Key", (-1.8, 2.0, 1.9), 27.0, 1.8, (1.0, 0.995, 0.99))
        add_area_light(col, "MGY_Studio_Fill", (2.1, 1.0, 1.6), 15.0, 1.6, (0.95, 0.975, 1.0))
        add_area_light(col, "MGY_Studio_Rim", (0.0, 2.0, -0.5), 19.0, 2.2, (0.97, 0.985, 1.0))

        if style == "light":
            add_cyclorama(col, "MGY_Studio_PorcelainCyc", (0.84, 0.865, 0.90), 0.72, 0.10)
    else:
        # Dark Studio or Dark-tone Alpha
        if style == "alpha":
            for o in bpy.data.objects:
                if is_background_obj(o):
                    o.hide_render = True
        if is_glb_import or not has_existing_lights:
            try:
                scene.view_settings.view_transform = "AgX"
                scene.view_settings.look = "AgX - Medium High Contrast"
            except Exception:
                pass
            w = bpy.data.worlds.new("MGY_DarkWorld")
            w.use_nodes = True
            wnt = w.node_tree
            wnt.nodes.clear()
            wout = wnt.nodes.new("ShaderNodeOutputWorld")
            wbg = wnt.nodes.new("ShaderNodeBackground")
            wbg.inputs[0].default_value = (0.008, 0.014, 0.024, 1.0)
            wbg.inputs[1].default_value = 0.65
            wnt.links.new(wbg.outputs["Background"], wout.inputs["Surface"])
            scene.world = w

            add_area_light(col, "MGY_Studio_DarkKey", (-1.9, 1.7, 1.8), 22.0, 1.6, (0.88, 0.95, 1.0))
            add_area_light(col, "MGY_Studio_DarkRim", (2.0, 1.2, -0.6), 28.0, 1.4, (0.45, 0.78, 1.0))
            add_area_light(col, "MGY_Studio_DarkTop", (0.0, 2.4, 0.4), 14.0, 2.0, (0.92, 0.96, 1.0))

            if style == "dark":
                add_cyclorama(col, "MGY_Studio_DarkCyc", (0.012, 0.018, 0.028), 0.42, 0.35)


# ---------------------------------------------------------------------------
# Main execution
# ---------------------------------------------------------------------------

def main() -> int:
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else sys.argv[1:]
    args = parse_args(argv)

    try:
        global bpy
        import bpy
    except ImportError:
        print("Error: This script must be run inside Blender:", file=sys.stderr)
        print("  blender -b --python scripts/render_device.py -- --input <file> --out <out.png>", file=sys.stderr)
        return 2

    # Parse resolution
    try:
        res_x_s, res_y_s = args.res.lower().split("x", 1)
        res_x, res_y = int(res_x_s), int(res_y_s)
    except Exception:
        raise ValueError(f"Invalid --res '{args.res}', expected WxH (e.g. 1920x1080)")

    # Load .blend or import .glb/.gltf
    is_glb_import = False
    if args.input:
        in_path = os.path.abspath(args.input)
        if not os.path.isfile(in_path):
            raise FileNotFoundError(f"Input file not found: {in_path}")
        ext = os.path.splitext(in_path)[1].lower()
        if ext == ".blend":
            bpy.ops.wm.open_mainfile(filepath=in_path)
        elif ext in (".glb", ".gltf"):
            bpy.ops.wm.read_factory_settings(use_empty=True)
            bpy.ops.import_scene.gltf(filepath=in_path)
            is_glb_import = True
        else:
            raise ValueError(f"Unsupported input format '{ext}'; expected .blend, .glb, or .gltf")

    scene = bpy.context.scene

    # Always disable compositor/Glare for alpha and light styles (zero glare halo / zero alpha pollution)
    if args.style in ("alpha", "light"):
        disable_compositor(scene)

    # Clear animation on cameras so CLI transforms stick
    if scene.camera:
        if scene.camera.animation_data:
            scene.camera.animation_data_clear()
        if scene.camera.data.animation_data:
            scene.camera.data.animation_data_clear()

    # Optional single-device isolation
    if args.device:
        target = find_device_root(args.device)
        if target is None:
            raise RuntimeError(f"Device '{args.device}' not found in scene.")
        target_tree = set()

        def collect_tree(o):
            target_tree.add(o)
            for ch in o.children:
                collect_tree(ch)

        collect_tree(target)
        for o in bpy.data.objects:
            if o.type in RENDERABLE_GEOM_TYPES and not is_background_obj(o) and o not in target_tree:
                o.hide_render = True
                o.hide_viewport = True

    active_meshes = find_hero_meshes()
    if not active_meshes:
        raise RuntimeError("No renderable device meshes found in scene.")

    # Parse --screen-map pairs
    screen_maps: list[tuple[str, str]] = []
    for item in args.screen_map:
        if "=" not in item:
            raise ValueError(f"Invalid --screen-map '{item}'; expected MaterialOrSlot=path")
        k, v = item.split("=", 1)
        screen_maps.append((k.strip(), v.strip()))

    # Determine light vs dark tone calibration
    all_screen_paths = ([args.screen] if args.screen else []) + [v for _, v in screen_maps]
    if args.style == "light":
        is_light_tone = True
    elif args.style == "dark":
        is_light_tone = False
    else:
        if args.tone == "light":
            is_light_tone = True
        elif args.tone == "dark":
            is_light_tone = False
        else:
            is_light_tone = estimate_screen_tone(all_screen_paths) == "light"

    # Swap primary --screen texture
    swapped_mats = []
    if args.screen:
        if args.device:
            mat = resolve_material(args.device, active_meshes)
            apply_screen_texture(mat, args.screen, is_light_tone)
            swapped_mats.append(mat.name)
        else:
            # Find first screen material on active meshes
            candidates = []
            seen = set()
            for o in active_meshes:
                for sl in o.material_slots:
                    if sl.material and sl.material.name not in seen and is_screen_material(sl.material):
                        seen.add(sl.material.name)
                        candidates.append(sl.material)
            if not candidates:
                raise RuntimeError("No screen material detected on active meshes; specify --screen-map Material=path.")
            apply_screen_texture(candidates[0], args.screen, is_light_tone)
            swapped_mats.append(candidates[0].name)

    # Swap --screen-map textures
    for mat_spec, img_path in screen_maps:
        mat = resolve_material(mat_spec, active_meshes)
        apply_screen_texture(mat, img_path, is_light_tone)
        swapped_mats.append(mat.name)

    # Configure render engine & resolution
    backend = configure_compute_backend(scene, args.engine, args.samples)
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    is_alpha = args.style == "alpha"
    scene.render.film_transparent = is_alpha

    out_path = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    ext_out = os.path.splitext(out_path)[1].lower()
    if ext_out in (".jpg", ".jpeg") and not is_alpha:
        scene.render.image_settings.file_format = "JPEG"
        scene.render.image_settings.quality = 92
        scene.render.image_settings.color_mode = "RGB"
    else:
        scene.render.image_settings.file_format = "PNG"
        scene.render.image_settings.color_mode = "RGBA" if is_alpha else "RGB"
        scene.render.image_settings.color_depth = "8"
        scene.render.image_settings.compression = 15

    # Ensure camera exists
    cam = scene.camera
    if cam is None:
        cam_data = bpy.data.cameras.new("MGY_AutoCamera")
        cam = bpy.data.objects.new("MGY_AutoCamera", cam_data)
        scene.collection.objects.link(cam)
        scene.camera = cam

    # Frame camera cleanly with requested angle & zero shift clipping
    fwd, up = detect_screen_orientation(active_meshes)
    yaw_map = {"front": 0.0, "left": -18.0, "right": 18.0}
    yaw_deg = yaw_map[args.angle]
    lens = args.lens if args.lens > 0 else (cam.data.lens if (not is_glb_import and cam.data.lens >= 35.0) else 68.0)

    has_existing_lights = any(o.type == "LIGHT" and not o.hide_render for o in bpy.data.objects)
    bounds_info = frame_camera_on_meshes(
        cam,
        active_meshes,
        fwd=fwd,
        up=up,
        yaw_deg=yaw_deg,
        fill_ratio=max(0.3, min(0.95, args.fill)),
        lens=lens,
    )

    # Setup studio environment (light porcelain / dark / alpha)
    build_studio_environment(
        scene,
        style=args.style,
        is_light_tone=is_light_tone,
        bounds_info=bounds_info,
        has_existing_lights=has_existing_lights,
        is_glb_import=is_glb_import,
    )

    # Render!
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)

    # Post-process transparent PNG: zero dirty RGB at alpha==0 + optional tight-crop with safety pad
    post_info = None
    if is_alpha and scene.render.image_settings.file_format == "PNG":
        post_info = clean_and_crop_alpha_png(out_path, tight_crop=args.tight_crop, pad=args.pad)

    print(
        f"[render_device] OK | backend={backend} | style={args.style} (tone={'light' if is_light_tone else 'dark'}) "
        f"| angle={args.angle} | swapped={swapped_mats} | out={out_path}"
    )
    if post_info:
        print(
            f"[render_device] ALPHA | orig={post_info['orig_size']} -> final={post_info['final_size']} "
            f"| dirty_zero_alpha_cleaned={post_info['dirty_zero_alpha_cleaned']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
