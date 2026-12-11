#!/usr/bin/env python3
"""
Gera os recursos visuais do tema GRUB do EonLux Legacy:
- Fundo em 1920x1080 (convertendo bootloader_final.jpeg/.jpg para eonlux-boot-bg.png
  ou gerando um fundo azul-marinho sólido via Cairo como fallback).
- Logotipo 160x160 (logo.png) com brilho radial e anéis em azul-marinho e ciano.
- Peças de moldura/seleção (menu_* e select_*) usando Cairo.
"""

import math
import os
import sys
import cairo
from PIL import Image


def ensure_background(theme_dir: str) -> None:
    src_jpeg = os.path.join(theme_dir, "bootloader_final.jpeg")
    src_jpg = os.path.join(theme_dir, "bootloader_final.jpg")
    dst_png = os.path.join(theme_dir, "eonlux-boot-bg.png")

    for candidate in (src_jpeg, src_jpg):
        if os.path.exists(candidate):
            with Image.open(candidate) as img:
                img.convert("RGB").resize(
                    (1920, 1080), Image.Resampling.LANCZOS
                ).save(dst_png, "PNG")
            os.remove(candidate)
            break

    if not os.path.exists(dst_png):
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1920, 1080)
        cr = cairo.Context(surf)
        cr.set_source_rgb(0.012, 0.055, 0.145)
        cr.rectangle(0, 0, 1920, 1080)
        cr.fill()
        surf.write_to_png(dst_png)


def ensure_logo(theme_dir: str) -> None:
    logo_path = os.path.join(theme_dir, "logo.png")
    if os.path.exists(logo_path):
        return

    lw, lh = 160, 160
    cx, cy = 80.0, 80.0
    logo = cairo.ImageSurface(cairo.FORMAT_ARGB32, lw, lh)
    lcr = cairo.Context(logo)

    glow = cairo.RadialGradient(cx, cy, 10, cx, cy, 76)
    glow.add_color_stop_rgba(0.0, 0.02, 0.12, 0.28, 0.55)
    glow.add_color_stop_rgba(1.0, 0.02, 0.12, 0.28, 0.00)
    lcr.set_source(glow)
    lcr.arc(cx, cy, 76, 0, math.tau)
    lcr.fill()

    lcr.set_line_width(10.5)
    lcr.set_line_cap(cairo.LINE_CAP_ROUND)
    lcr.set_source_rgb(0.92, 0.97, 1.00)
    lcr.arc(cx, cy, 48, math.radians(25), math.radians(205))
    lcr.stroke()

    lcr.set_source_rgb(0.161, 0.773, 1.000)
    lcr.arc(cx, cy, 48, math.radians(215), math.radians(385))
    lcr.stroke()

    lcr.save()
    lcr.translate(cx, cy)
    lcr.rotate(math.radians(-28))
    lcr.scale(1.0, 0.42)
    lcr.set_line_width(8.5)
    lcr.set_source_rgba(0.35, 0.88, 1.00, 0.96)
    lcr.arc(0, 0, 58, 0, math.tau)
    lcr.stroke()
    lcr.restore()

    logo.write_to_png(logo_path)


def make_box(theme_dir: str, prefix: str, fill_rgba: tuple, border_rgba: tuple) -> None:
    c_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 32, 32)
    ccr = cairo.Context(c_surf)
    ccr.set_source_rgba(*fill_rgba)
    ccr.rectangle(0, 0, 32, 32)
    ccr.fill()
    c_surf.write_to_png(os.path.join(theme_dir, f"{prefix}_c.png"))

    for side in ("n", "s", "e", "w", "nw", "ne", "sw", "se"):
        s_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
        scr = cairo.Context(s_surf)
        scr.set_source_rgba(*fill_rgba)
        scr.rectangle(0, 0, 8, 8)
        scr.fill()
        scr.set_source_rgba(*border_rgba)
        if "n" in side:
            scr.rectangle(0, 0, 8, 2)
        if "s" in side:
            scr.rectangle(0, 6, 8, 2)
        if "w" in side:
            scr.rectangle(0, 0, 2, 8)
        if "e" in side:
            scr.rectangle(6, 0, 2, 8)
        scr.fill()
        s_surf.write_to_png(os.path.join(theme_dir, f"{prefix}_{side}.png"))


def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: generate_grub_theme.py <diretorio_do_tema>", file=sys.stderr)
        sys.exit(1)

    theme_dir = sys.argv[1]
    os.makedirs(theme_dir, exist_ok=True)

    ensure_background(theme_dir)
    ensure_logo(theme_dir)
    make_box(theme_dir, "menu", (0.012, 0.055, 0.125, 0.85), (0.161, 0.773, 1.000, 0.60))
    make_box(theme_dir, "select", (0.040, 0.360, 0.720, 0.92), (0.250, 0.850, 1.000, 0.95))


if __name__ == "__main__":
    main()
