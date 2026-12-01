#!/usr/bin/env python3
"""Export an academic SVG diagram to cropped vector PDF and high-DPI PNG."""
from __future__ import annotations

import argparse
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


def _parse_length(val: str | None, default: float) -> float:
    if not val:
        return default
    m = re.match(r"^\s*([+-]?[\d.]+)", val)
    return float(m.group(1)) if m else default


def _transform_scale_factor(transform: str | None) -> float:
    """Return the minimum linear scale factor from an SVG transform attribute."""
    if not transform:
        return 1.0
    factor = 1.0
    for kind, body in re.findall(r"(scale|matrix)\s*\(([^)]+)\)", transform):
        nums = [float(x) for x in re.findall(r"[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?", body)]
        if kind == "scale" and nums:
            sx = abs(nums[0])
            sy = abs(nums[1]) if len(nums) > 1 else sx
            factor *= min(sx, sy)
        elif kind == "matrix" and len(nums) >= 4:
            a, b, c, d = nums[0], nums[1], nums[2], nums[3]
            factor *= min(math.hypot(a, b), math.hypot(c, d))
    return factor


def audit_print_fonts(
    svg_path: Path,
    print_width_pt: float = 430.0,
    min_print_pt: float = 7.0,
) -> dict:
    """Audit effective SVG font sizes against A4 print legibility when scaled to print_width_pt."""
    tree = ET.parse(svg_path)
    root = tree.getroot()
    vb = root.attrib.get("viewBox", "")
    vb_nums = [float(x) for x in re.findall(r"[+-]?(?:\d+\.?\d*|\.\d+)", vb)]
    if len(vb_nums) == 4 and vb_nums[2] > 0:
        vb_width = vb_nums[2]
    else:
        vb_width = _parse_length(root.attrib.get("width"), 1000.0)
        if vb_width <= 0:
            vb_width = 1000.0

    scale_pt_per_px = print_width_pt / vb_width
    text_sizes: list[float] = []
    violations: list[dict] = []

    def walk(elem: ET.Element, cum_scale: float) -> None:
        local_scale = _transform_scale_factor(elem.attrib.get("transform"))
        next_scale = cum_scale * local_scale
        tag = elem.tag.split("}")[-1].lower()
        if tag == "text":
            raw_attr = elem.attrib.get("font-size")
            if raw_attr is None and "style" in elem.attrib:
                m = re.search(r"font-size\s*:\s*([^;]+)", elem.attrib["style"])
                if m:
                    raw_attr = m.group(1)
            raw_px = _parse_length(raw_attr, 16.0)
            eff_px = raw_px * next_scale
            printed_pt = eff_px * scale_pt_per_px
            label = re.sub(r"\s+", " ", "".join(elem.itertext())).strip()
            if label:
                text_sizes.append(printed_pt)
                if printed_pt < min_print_pt:
                    violations.append(
                        {
                            "label": label[:36],
                            "raw_px": round(raw_px, 2),
                            "cum_scale": round(next_scale, 3),
                            "effective_px": round(eff_px, 2),
                            "printed_pt": round(printed_pt, 2),
                        }
                    )
        for child in elem:
            walk(child, next_scale)

    walk(root, 1.0)
    return {
        "viewbox_width": vb_width,
        "scale_pt_per_px": scale_pt_per_px,
        "text_count": len(text_sizes),
        "min_printed_pt": round(min(text_sizes), 2) if text_sizes else None,
        "violations": violations,
    }


def _fontconfig_env() -> dict[str, str]:
    env = dict(os.environ)
    font_dirs = [
        "/Applications/Microsoft Word.app/Contents/Resources/DFonts",
        "/System/Library/Fonts",
        "/System/Library/Fonts/Supplemental",
        str(Path.home() / "Library/Fonts"),
    ]
    existing = [d for d in font_dirs if Path(d).exists()]
    if existing and not env.get("FONTCONFIG_FILE"):
        tmp_conf = Path(tempfile.gettempdir()) / "academic_svg_fonts.conf"
        dirs_xml = "".join(f"<dir>{d}</dir>" for d in existing)
        tmp_conf.write_text(
            f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">'
            f'<fontconfig>{dirs_xml}<cachedir>{tempfile.gettempdir()}/fc_cache</cachedir></fontconfig>',
            encoding="utf-8",
        )
        env["FONTCONFIG_FILE"] = str(tmp_conf)
    return env


def export_svg(svg_path: Path, outdir: Path, dpi: int) -> tuple[Path | None, Path | None]:
    outdir.mkdir(parents=True, exist_ok=True)
    stem = svg_path.stem
    pdf_out = outdir / f"{stem}.pdf"
    png_out = outdir / f"{stem}.png"
    env = _fontconfig_env()
    zoom = dpi / 96.0

    rsvg = shutil.which("rsvg-convert")
    inkscape = shutil.which("inkscape")

    if rsvg:
        subprocess.run([rsvg, "-f", "pdf", "-o", str(pdf_out), str(svg_path)], check=True, env=env)
        subprocess.run(
            [rsvg, "-z", f"{zoom:.3f}", "-f", "png", "-o", str(png_out), str(svg_path)],
            check=True,
            env=env,
        )
        return pdf_out, png_out

    if inkscape:
        subprocess.run(
            [inkscape, str(svg_path), "--export-area-drawing", "--export-filename", str(pdf_out)],
            check=True,
            env=env,
        )
        subprocess.run(
            [inkscape, str(svg_path), "--export-area-drawing", f"--export-dpi={dpi}", "--export-filename", str(png_out)],
            check=True,
            env=env,
        )
        return pdf_out, png_out

    try:
        import cairosvg

        cairosvg.svg2pdf(url=str(svg_path), write_to=str(pdf_out))
        cairosvg.svg2png(url=str(svg_path), write_to=str(png_out), scale=zoom)
        return pdf_out, png_out
    except ImportError as exc:
        raise RuntimeError(
            "No SVG renderer found. Install `rsvg-convert` (`brew install librsvg`), "
            "`inkscape`, or `pip install cairosvg`."
        ) from exc


def main() -> None:
    parser = argparse.ArgumentParser(description="Export SVG to cropped PDF and high-DPI PNG.")
    parser.add_argument("svg", type=Path, help="Input .svg file")
    parser.add_argument("--outdir", type=Path, default=None, help="Output directory (defaults to SVG parent)")
    parser.add_argument("--dpi", type=int, default=300, help="PNG export DPI (default: 300)")
    parser.add_argument(
        "--print-width-pt",
        type=float,
        default=430.0,
        help="Target printed width in pt on A4 thesis column (default: 430.0, ~0.98\\linewidth)",
    )
    parser.add_argument(
        "--min-print-pt",
        type=float,
        default=7.0,
        help="Minimum legible printed font size in pt (default: 7.0)",
    )
    parser.add_argument(
        "--strict-print-audit",
        action="store_true",
        help="Exit with code 2 if any text label prints smaller than --min-print-pt",
    )
    parser.add_argument(
        "--no-print-audit",
        action="store_true",
        help="Skip automated A4 print-font legibility audit",
    )
    args = parser.parse_args()

    svg_path = args.svg.resolve()
    outdir = (args.outdir or svg_path.parent).resolve()
    pdf_out, png_out = export_svg(svg_path, outdir, args.dpi)
    print(f"Exported PDF: {pdf_out}")
    print(f"Exported PNG: {png_out}")

    if not args.no_print_audit:
        report = audit_print_fonts(
            svg_path,
            print_width_pt=args.print_width_pt,
            min_print_pt=args.min_print_pt,
        )
        min_pt = report["min_printed_pt"]
        min_str = f"{min_pt:.2f}pt" if min_pt is not None else "n/a"
        n_viol = len(report["violations"])
        status = "PASS" if n_viol == 0 else f"WARN ({n_viol} < {args.min_print_pt:.1f}pt)"
        print(
            f"Print-Font Audit [{status}]: vb={report['viewbox_width']:.0f}px, "
            f"scale={report['scale_pt_per_px']:.3f} pt/px, texts={report['text_count']}, "
            f"min_printed={min_str}"
        )
        for v in report["violations"]:
            print(
                f"  - {v['label']!r}: eff={v['effective_px']:.1f}px "
                f"(raw={v['raw_px']}px * scale={v['cum_scale']}) -> {v['printed_pt']:.2f}pt"
            )
        if args.strict_print_audit and n_viol > 0:
            sys.exit(2)


if __name__ == "__main__":
    main()
