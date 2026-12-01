"""Pure-Python SVG primitives for clean, publication-grade academic diagrams.

Zero third-party dependencies. Produces crisp pure-white SVGs with SimSun +
Times New Roman typography, borderless 3-face 3D volumes, unfolded ML/robotics
primitives, single-outline operators, and merged orthogonal bus routing.
"""
from __future__ import annotations

from html import escape
import re
import urllib.parse
import urllib.request

PALETTES = {
    # Harmonious 4-family Nordic Academic palette (best for MARL / GNN / RL)
    "nordic": {
        "ink": "#2B343D",
        "muted": "#5E6A75",
        "blue": ("#DCE8F4", "#B3CCE6", "#8BAED4", "#4A729B"),
        "sage": ("#DCEFE6", "#B4DBC9", "#8CC0AA", "#417E66"),
        "apricot": ("#FCEAD9", "#F3CCB0", "#E3AC84", "#B86B35"),
        "lav": ("#EAE6F5", "#CEC5E6", "#AEA1D4", "#665897"),
        "grey": ("#F1F3F5", "#DEE2E6", "#CED4DA", "#7B858F"),
        "coral": ("#FBEAEA", "#F1C4C4", "#DE9E9E", "#A94C4C"),
    },
    # Low-saturation Morandi palette (best for ReAct / LLM / Closed-loop systems)
    "morandi_loop": {
        "ink": "#2C353D",
        "muted": "#5C6873",
        "blue": ("#F1F6FA", "#D7E5F2", "#B5CDE2", "#4E7496"),
        "sage": ("#EFF7F3", "#D2E8DC", "#A9CEBA", "#3B7257"),
        "apricot": ("#FDF5EC", "#F6DFC6", "#E5BD92", "#A65C2B"),
        "lav": ("#F4F1FA", "#E0D9F0", "#C5B9E0", "#5E507A"),
        "grey": ("#F3F5F7", "#E2E6EA", "#CDD4DB", "#6E7781"),
        "coral": ("#FBF1F1", "#F2D2D2", "#DEACAC", "#964444"),
    },
    # Classic 6-tone CV / MS3Match palette (high contrast multi-stage modules)
    "ms3match": {
        "ink": "#262626",
        "muted": "#595959",
        "blue": ("#D9E2F3", "#B8CCE4", "#8EA9DB", "#2F5597"),
        "sage": ("#E2EFDA", "#C5E0B4", "#A9D18E", "#548235"),
        "apricot": ("#FCE4D6", "#F8CBAD", "#F4B183", "#C55A11"),
        "yellow": ("#FFF2CC", "#FFE699", "#FFD966", "#BF9000"),
        "lav": ("#EDE7F6", "#D1C4E9", "#B39DDB", "#5E35B1"),
        "grey": ("#F2F2F2", "#D9D9D9", "#BFBFBF", "#7F7F7F"),
        "coral": ("#FBE9E7", "#FFCCBC", "#FFAB91", "#BF360C"),
    },
    # Nature Publishing Group (NPG) style high-clarity journal palette
    "nature_npg": {
        "ink": "#222A35",
        "muted": "#5A6472",
        "blue": ("#DCE3F2", "#A5B4D4", "#768AB8", "#3C5488"),
        "sage": ("#D6F0EB", "#8CD3C5", "#4BB7A5", "#00A087"),
        "cyan": ("#DBF2F8", "#9BDCEF", "#6CCCE5", "#4DBBD5"),
        "apricot": ("#FDECE6", "#F8C6B6", "#F5AE98", "#D97B59"),
        "lav": ("#E7EAF2", "#C2C8DA", "#9FA9C4", "#6C789A"),
        "grey": ("#F2F3F5", "#DDE0E5", "#C6CBD3", "#7E8691"),
        "coral": ("#FCE0DC", "#F4A79B", "#EC7968", "#E64B35"),
    },
    # Okabe-Ito (Nature Methods colorblind-safe gold standard)
    "okabe_ito": {
        "ink": "#222A35",
        "muted": "#5A6472",
        "blue": ("#D6EAF8", "#8EC3E6", "#499CD4", "#0072B2"),
        "sage": ("#D4F0E7", "#87D4BD", "#42B998", "#009E73"),
        "cyan": ("#DFF1FB", "#A4D7F4", "#7BC5EE", "#56B4E9"),
        "apricot": ("#FDF0D5", "#F5CF82", "#EEB642", "#E69F00"),
        "lav": ("#F4E3ED", "#DFB5CD", "#D595B9", "#CC79A7"),
        "grey": ("#F2F3F5", "#DFE2E6", "#C9CFD6", "#7F8790"),
        "coral": ("#FBE2D5", "#F0AE8D", "#E37E4B", "#D55E00"),
    },
    # Paul Tol Bright (IEEE / Science print & colorblind-safe scheme)
    "tol_bright": {
        "ink": "#232B33",
        "muted": "#5B646E",
        "blue": ("#DCE6F2", "#A4BEDB", "#729AC4", "#4477AA"),
        "sage": ("#D9EFE0", "#97CFA7", "#5CAF73", "#228833"),
        "cyan": ("#DDF4FB", "#A4E1F5", "#81D4F0", "#66CCEE"),
        "apricot": ("#F7F3D7", "#E8DF9B", "#DACB6C", "#CCBB44"),
        "lav": ("#F1DCE9", "#D69EC0", "#BF6B9E", "#AA3377"),
        "grey": ("#F2F3F5", "#E0E3E7", "#C8CDD4", "#7F8790"),
        "coral": ("#FCE0E4", "#F6A6B0", "#F18290", "#EE6677"),
    },
    # Grounding DINO (ECCV 2024 — cross-modal blue/yellow-green/gold + purple section tabs)
    "grounding_dino": {
        "ink": "#252C34",
        "muted": "#5A6572",
        "blue": ("#E4EEF8", "#B7D3ED", "#79AEDC", "#4A82B5"),
        "sage": ("#F3F6E8", "#E0E6C3", "#CFDCD1", "#6D8458"),
        "apricot": ("#FFF5D6", "#FFDC74", "#F2C64B", "#B8860B"),
        "lav": ("#EFE8F6", "#9D77AA", "#85529F", "#7030A0"),
        "grey": ("#F3F5F7", "#E2E6EA", "#C9D1D9", "#6E7781"),
        "coral": ("#FBEAEA", "#F1C4C4", "#DE9E9E", "#C0392B"),
    },
    # BLIP (ICML 2022 — ultra-soft weight-sharing pastels + charcoal slate)
    "blip_pastel": {
        "ink": "#404D52",
        "muted": "#5A6C73",
        "blue": ("#E8F5FC", "#C2E9F8", "#9BD6EE", "#4C87A6"),
        "apricot": ("#FEF1DF", "#FCE0B9", "#F5CB92", "#B57A36"),
        "coral": ("#FDEEE6", "#FCDDC7", "#F2BEA0", "#B86B4B"),
        "sage": ("#F4F9CE", "#E2F0D9", "#C5DFB8", "#5A8752"),
        "yellow": ("#FFF7D6", "#FFE699", "#DDC784", "#9E7E24"),
        "lav": ("#EEF3FA", "#DEEAF6", "#C2D6EA", "#5A6C73"),
        "grey": ("#F5F2EE", "#E6DFD5", "#B9A487", "#978477"),
    },
    # Decision Transformer (NeurIPS 2021 — crisp RL/sequence role colors + slate backbone)
    "decision_tf": {
        "ink": "#2D3A4B",
        "muted": "#566E8B",
        "blue": ("#DCEEF8", "#85BCDA", "#3C96C7", "#0173B2"),
        "sage": ("#D8F3EB", "#84D0BB", "#3AB897", "#019E73"),
        "apricot": ("#FBF0D9", "#EFCA8B", "#E6AA45", "#DE8F06"),
        "coral": ("#F9E5D8", "#E8B287", "#DC8444", "#D05F07"),
        "lav": ("#E2EAF0", "#C5D2DE", "#93A8C1", "#566E8B"),
        "grey": ("#F2F4F7", "#E2EAF0", "#93A8C1", "#566E8B"),
    },
}


def fetch_iconify_svg(icon_id: str, color: str | None = None, timeout: float = 5.0) -> str:
    """Fetch a raw SVG icon from the public Iconify REST API (yesicon.app backend).

    Example icon_id: 'lucide:truck', 'tabler:route', 'heroicons:shield-check'.
    """
    if ":" not in icon_id:
        raise ValueError(f"Expected 'prefix:name' icon_id, got {icon_id!r}")
    prefix, name = icon_id.split(":", 1)
    url = f"https://api.iconify.design/{urllib.parse.quote(prefix)}/{urllib.parse.quote(name)}.svg"
    if color:
        url += "?" + urllib.parse.urlencode({"color": color})
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


class SvgCanvas:
    """Builder for standalone academic SVG diagrams with clean fonts & markers."""

    def __init__(self, width: int = 960, height: int = 560, palette: str = "nordic"):
        if palette not in PALETTES:
            raise ValueError(f"Unknown palette {palette!r}; choose from {list(PALETTES)}")
        self.width = width
        self.height = height
        self.pal = PALETTES[palette]
        self.ink = self.pal["ink"]
        self.muted = self.pal["muted"]
        self.extra_defs: list[str] = []
        self.bg_elements: list[str] = []
        self.elements: list[str] = []
        self._grad_counter = 0

    def min_font_px(self, min_print_pt: float = 7.0, print_width_pt: float = 430.0) -> float:
        """Return the minimum SVG font-size (px) required to print >= min_print_pt at print_width_pt."""
        return round(min_print_pt * self.width / max(print_width_pt, 1.0), 1)

    def add(self, snippet: str) -> None:
        self.elements.append(snippet)

    def zone_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        color: str = "#C97A3D",
        title_color: str | None = None,
        rx: float = 10,
        title_size: float = 18.0,
        header_style: str = "center",
        accent_color: str | None = None,
    ) -> None:
        """Pure-white dashed grouping zone (`fill='none'`, never tinted).

        header_style:
          - 'center': centered header text (classic dual-branch style)
          - 'accent_bar': left-aligned vertical rounded accent pill + header text
            (keeps center-top whitespace clear in multi-column layouts)
        """
        tc = title_color or color
        ac = accent_color or color
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="none" stroke="{color}" stroke-width="1.35" stroke-dasharray="6 4"/>'
        )
        if title:
            if header_style == "accent_bar":
                self.add(f'<rect x="{x + 13:.1f}" y="{y + 12:.1f}" width="4" height="17" rx="1.5" fill="{ac}"/>')
                self.add(
                    f'<text x="{x + 24:.1f}" y="{y + 26:.1f}" font-size="{title_size}" '
                    f'font-weight="600" style="text-anchor: start; fill: {tc};">{title}</text>'
                )
            else:
                self.add(
                    f'<text x="{x + w / 2:.1f}" y="{y + 24}" font-size="{title_size}" '
                    f'font-weight="600" style="fill: {tc};">{title}</text>'
                )

    def cube3d(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        fam: str = "blue",
        label: str = "",
        sub: str = "",
        dim: str = "",
        dx: float = 10,
        dy: float = 8,
    ) -> None:
        """Borderless 3-face shaded 3D tensor volume."""
        top, front, side, _ = self.pal[fam]
        parts = ["<g>"]
        parts.append(
            f'<polygon points="{x},{y} {x+dx},{y-dy} {x+w+dx},{y-dy} {x+w},{y}" fill="{top}"/>'
        )
        parts.append(
            f'<polygon points="{x+w},{y} {x+w+dx},{y-dy} {x+w+dx},{y+h-dy} {x+w},{y+h}" fill="{side}"/>'
        )
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{front}"/>')
        if label:
            ly = y + h * (0.46 if sub else 0.57)
            parts.append(f'<text x="{x + w/2:.1f}" y="{ly:.1f}" font-size="17.5">{label}</text>')
        if sub:
            parts.append(
                f'<text x="{x + w/2:.1f}" y="{y + h*0.79:.1f}" font-size="16" '
                f'style="fill: {self.muted};">{sub}</text>'
            )
        if dim:
            parts.append(
                f'<text x="{x + w - 5:.1f}" y="{y + h - 5:.1f}" font-size="16" '
                f'fill="#46525E" style="text-anchor: end;">{dim}</text>'
            )
        parts.append("</g>")
        self.add("\n".join(parts))

    def slab_stack(
        self,
        x: float,
        y: float,
        slabs: list[tuple[str, str]],
        w: float = 18,
        h: float = 48,
        gap: float = 2,
        dx: float = 7,
        dy: float = 6,
    ) -> None:
        """Multi-color stacked 3D feature slices."""
        parts = ["<g>"]
        cx = x
        for fam, lbl in slabs:
            top, front, side, _ = self.pal[fam]
            parts.append(
                f'<polygon points="{cx},{y} {cx+dx},{y-dy} {cx+w+dx},{y-dy} {cx+w},{y}" fill="{top}"/>'
            )
            parts.append(
                f'<polygon points="{cx+w},{y} {cx+w+dx},{y-dy} {cx+w+dx},{y+h-dy} {cx+w},{y+h}" fill="{side}"/>'
            )
            parts.append(f'<rect x="{cx}" y="{y}" width="{w}" height="{h}" fill="{front}"/>')
            if lbl:
                parts.append(f'<text x="{cx + w/2:.1f}" y="{y + h/2 + 5.5:.1f}" font-size="16">{lbl}</text>')
            cx += w + gap
        parts.append("</g>")
        self.add("\n".join(parts))

    def mlp_glyph(
        self,
        cx: float,
        cy: float,
        layers: tuple[int, ...] = (3, 4, 3),
        w: float = 46,
        h: float = 38,
        fam: str = "sage",
    ) -> None:
        """Unfolded multi-layer perceptron node-edge glyph without a box."""
        node_fill, _, _, accent = self.pal[fam]
        xs = [cx - w / 2 + i * (w / max(1, len(layers) - 1)) for i in range(len(layers))]
        pts: list[list[tuple[float, float]]] = []
        for lx, cnt in zip(xs, layers):
            ys = [cy] if cnt == 1 else [cy - h / 2 + k * (h / (cnt - 1)) for k in range(cnt)]
            pts.append([(lx, yy) for yy in ys])
        parts = ["<g>"]
        for i in range(len(pts) - 1):
            for x1, y1 in pts[i]:
                for x2, y2 in pts[i + 1]:
                    parts.append(
                        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                        f'stroke="{accent}" stroke-width="0.9" opacity="0.72"/>'
                    )
        for layer in pts:
            for px, py in layer:
                parts.append(
                    f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.1" '
                    f'fill="{node_fill}" stroke="{accent}" stroke-width="1.2"/>'
                )
        parts.append("</g>")
        self.add("\n".join(parts))

    def graph_attn_glyph(self, x: float, y: float, fam: str = "sage", hub_sym: str = "α") -> None:
        """Unfolded graph attention glyph with weighted edges converging to a hub."""
        light, mid, dark, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <line x1="8" y1="6" x2="72" y2="25" stroke="{accent}" stroke-width="2.1"/>
  <line x1="12" y1="42" x2="72" y2="25" stroke="{dark}" stroke-width="1.4"/>
  <line x1="36" y1="16" x2="72" y2="25" stroke="{accent}" stroke-width="2.4"/>
  <line x1="34" y1="46" x2="72" y2="25" stroke="{mid}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="8" y1="6" x2="36" y2="16" stroke="{dark}" stroke-width="1.0" opacity="0.65"/>
  <line x1="12" y1="42" x2="34" y2="46" stroke="{dark}" stroke-width="1.0" opacity="0.65"/>
  <circle cx="8" cy="6" r="6" fill="{mid}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="12" cy="42" r="5.5" fill="{mid}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="36" cy="16" r="6.5" fill="{light}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="34" cy="46" r="5" fill="#DEE2E6" stroke="#7B858F" stroke-width="1.0"/>
  <circle cx="74" cy="25" r="12" fill="{dark}" stroke="{accent}" stroke-width="1.4"/>
  <text x="74" y="30" font-size="16" style="fill: white;" font-weight="600"><tspan class="it">{escape(hub_sym)}</tspan></text>
</g>'''
        )

    def matrix_grid(
        self,
        x: float,
        y: float,
        rows: int = 2,
        cols: int = 4,
        active_cells: set[tuple[int, int]] | None = None,
        fam: str = "sage",
        cell: float = 22,
        gap: float = 2,
        show_zero: bool = True,
    ) -> None:
        """Bracketed `[ ... ]` feature matrix with hatched zero-padded empty slots."""
        _, mid, _, accent = self.pal[fam]
        active = active_cells or {(0, 0), (0, 1), (1, 0)}
        total_w = cols * cell + (cols - 1) * gap
        total_h = rows * cell + (rows - 1) * gap
        parts = [f'<g transform="translate({x},{y})">']
        parts.append(f'<path d="M3,-2 h-5 v{total_h+4} h5" fill="none" stroke="{accent}" stroke-width="1.5"/>')
        parts.append(
            f'<path d="M{total_w-3},-2 h5 v{total_h+4} h-5" fill="none" stroke="{accent}" stroke-width="1.5"/>'
        )
        for r in range(rows):
            for c in range(cols):
                cx = c * (cell + gap)
                cy = r * (cell + gap)
                if (r, c) in active:
                    parts.append(
                        f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="2" '
                        f'fill="{mid}" stroke="white" stroke-width="1.4"/>'
                    )
                else:
                    parts.append(
                        f'<rect x="{cx}" y="{cy}" width="{cell}" height="{cell}" rx="2" '
                        f'fill="url(#hatch)" stroke="#CBD2D9" stroke-width="0.9"/>'
                    )
                    if show_zero:
                        parts.append(
                            f'<text x="{cx + cell/2:.1f}" y="{cy + cell/2 + 5.5:.1f}" '
                            f'font-size="16" style="fill: #7B858F;">0</text>'
                        )
        parts.append("</g>")
        self.add("\n".join(parts))

    def bar_spectrum(
        self,
        x: float,
        y: float,
        heights: list[float],
        highlight_idx: list[int] | None = None,
        fam_hi: str = "apricot",
        fam_lo: str = "blue",
        bar_w: float = 7,
        gap: float = 3,
        baseline_h: float = 40,
        threshold_y: float | None = None,
    ) -> None:
        """Compact vertical score/Q-value bar spectrum without a containing box."""
        _, hi_fill, _, hi_stroke = self.pal[fam_hi]
        _, lo_fill, _, _ = self.pal[fam_lo]
        hi_set = set(highlight_idx or [])
        parts = [f'<g transform="translate({x},{y})">']
        for idx, h in enumerate(heights):
            bx = idx * (bar_w + gap)
            by = baseline_h - h
            if idx in hi_set:
                parts.append(
                    f'<rect x="{bx}" y="{by}" width="{bar_w}" height="{h}" rx="1" '
                    f'fill="{hi_fill}" stroke="{hi_stroke}" stroke-width="0.8"/>'
                )
            else:
                parts.append(f'<rect x="{bx}" y="{by}" width="{bar_w}" height="{h}" rx="1" fill="{lo_fill}"/>')
        total_w = len(heights) * (bar_w + gap) - gap
        parts.append(f'<line x1="-3" y1="{baseline_h}" x2="{total_w+3}" y2="{baseline_h}" stroke="{self.muted}" stroke-width="1"/>')
        if threshold_y is not None:
            parts.append(
                f'<line x1="-3" y1="{threshold_y}" x2="{total_w+3}" y2="{threshold_y}" '
                f'stroke="{hi_stroke}" stroke-width="1" stroke-dasharray="3 2"/>'
            )
        parts.append("</g>")
        self.add("\n".join(parts))

    def op_circle(self, cx: float, cy: float, kind: str = "C", r: float = 13.0, font_size: float = 16.5) -> None:
        """Crisp single-outline operator circle (`C`, `plus`, `dot`, or `mul`)."""
        if kind == "dot":
            _, _, _, accent = self.pal["apricot"]
            self.add(
                f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{self.ink}" stroke-width="1.35"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r*0.38:.1f}" fill="{accent}"/></g>'
            )
        elif kind == "plus":
            d = r * 0.48
            self.add(
                f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{self.ink}" stroke-width="1.35"/>'
                f'<line x1="{cx-d:.1f}" y1="{cy}" x2="{cx+d:.1f}" y2="{cy}" stroke="{self.ink}" stroke-width="1.5" stroke-linecap="round"/>'
                f'<line x1="{cx}" y1="{cy-d:.1f}" x2="{cx}" y2="{cy+d:.1f}" stroke="{self.ink}" stroke-width="1.5" stroke-linecap="round"/></g>'
            )
        elif kind == "mul":
            d = r * 0.36
            self.add(
                f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{self.ink}" stroke-width="1.35"/>'
                f'<line x1="{cx-d:.1f}" y1="{cy-d:.1f}" x2="{cx+d:.1f}" y2="{cy+d:.1f}" stroke="{self.ink}" stroke-width="1.5" stroke-linecap="round"/>'
                f'<line x1="{cx-d:.1f}" y1="{cy+d:.1f}" x2="{cx+d:.1f}" y2="{cy-d:.1f}" stroke="{self.ink}" stroke-width="1.5" stroke-linecap="round"/></g>'
            )
        else:
            self.add(
                f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{self.ink}" stroke-width="1.35"/>'
                f'<text x="{cx}" y="{cy + font_size * 0.34:.1f}" font-size="{font_size}" font-weight="600">{escape(kind)}</text></g>'
            )

    def math_sum(self, cx: float, cy: float, sublabel: str = "") -> None:
        """Standalone lightweight Sigma symbol (no enclosing circle)."""
        self.add(f'<text x="{cx}" y="{cy+8}" font-size="25" font-weight="500">∑</text>')
        if sublabel:
            self.add(f'<text x="{cx}" y="{cy+28}" font-size="16" style="fill: {self.muted};">{sublabel}</text>')

    def arrow(
        self,
        pts: list[tuple[float, float]],
        color: str | None = None,
        w: float = 1.5,
        dash: str = "",
        marker: str = "arrow",
    ) -> None:
        c = color or self.ink
        d = "M " + " L ".join(f"{x},{y}" for x, y in pts)
        da = f' stroke-dasharray="{dash}"' if dash else ""
        me = f' marker-end="url(#{marker})"' if marker else ""
        self.add(
            f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round"{da}{me}/>'
        )

    def merge_bus(
        self,
        sources: list[tuple[float, float]],
        bus_x: float,
        target: tuple[float, float],
        color: str | None = None,
        marker: str = "arrow",
        show_dots: bool = False,
    ) -> None:
        """Merge multiple horizontal outputs onto one clean vertical bus."""
        c = color or self.ink
        ys = [y for _, y in sources] + [target[1]]
        y_min, y_max = min(ys), max(ys)
        for sx, sy in sources:
            self.arrow([(sx, sy), (bus_x, sy)], color=c, marker="")
            if show_dots and y_min < sy < y_max:
                self.add(f'<circle cx="{bus_x}" cy="{sy}" r="2.8" fill="{c}"/>')
        # Spine + single terminal arrowhead
        self.arrow([(bus_x, y_max), (bus_x, target[1]), target], color=c, marker=marker)
        if y_min < target[1]:
            self.arrow([(bus_x, y_min), (bus_x, target[1])], color=c, marker="")

    # -------------------- Domain Vector Icons --------------------

    def agv_icon(self, x: float, y: float, angle_deg: float = 0, highlight: bool = False) -> None:
        fam = "apricot" if highlight else "blue"
        _, fill, dark, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y}) rotate({angle_deg})">
  <path d="M-11 -14 Q0 -25 11 -14" fill="none" stroke="{dark}" stroke-width="1.5" stroke-dasharray="2.5 2"/>
  <rect x="-12.5" y="-6" width="3" height="12" rx="1" fill="#46525E"/>
  <rect x="9.5" y="-6" width="3" height="12" rx="1" fill="#46525E"/>
  <rect x="-9.5" y="-11.5" width="19" height="23" rx="4.5" fill="{fill}" stroke="{accent}" stroke-width="1.3"/>
  <polygon points="0,-8.5 4.8,-1.5 -4.8,-1.5" fill="{accent}"/>
  <circle cx="0" cy="4.5" r="2.2" fill="white" opacity="0.85"/>
</g>'''
        )

    def drone_icon(self, x: float, y: float, fam: str = "blue") -> None:
        _, fill, _, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <line x1="-11" y1="-11" x2="11" y2="11" stroke="{accent}" stroke-width="1.6"/>
  <line x1="-11" y1="11" x2="11" y2="-11" stroke="{accent}" stroke-width="1.6"/>
  <circle cx="-11" cy="-11" r="5" fill="none" stroke="{accent}" stroke-width="1.1"/>
  <circle cx="11" cy="-11" r="5" fill="none" stroke="{accent}" stroke-width="1.1"/>
  <circle cx="-11" cy="11" r="5" fill="none" stroke="{accent}" stroke-width="1.1"/>
  <circle cx="11" cy="11" r="5" fill="none" stroke="{accent}" stroke-width="1.1"/>
  <rect x="-5" y="-5" width="10" height="10" rx="2.5" fill="{fill}" stroke="{accent}" stroke-width="1.2"/>
</g>'''
        )

    def beacon_icon(self, x: float, y: float, fam: str = "apricot") -> None:
        light, _, _, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <circle cx="0" cy="0" r="9.5" fill="{light}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="0" cy="0" r="4.2" fill="{accent}"/>
  <path d="M-13 0h4.5 M8.5 0h4.5 M0 -13v4.5 M0 8.5v4.5" stroke="{accent}" stroke-width="1.1"/>
</g>'''
        )

    def chip_icon(self, x: float, y: float, fam: str = "apricot") -> None:
        light, fill, _, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <path d="M-6,-13 v3 M0,-13 v3 M6,-13 v3 M-6,10 v3 M0,10 v3 M6,10 v3 M-13,-6 h3 M-13,0 h3 M-13,6 h3 M10,-6 h3 M10,0 h3 M10,6 h3"
        stroke="{accent}" stroke-width="1.2" stroke-linecap="round"/>
  <rect x="-10" y="-10" width="20" height="20" rx="3" fill="{light}" stroke="{accent}" stroke-width="1.3"/>
  <rect x="-5" y="-5" width="10" height="10" rx="1.5" fill="{fill}" stroke="{accent}" stroke-width="1"/>
</g>'''
        )

    def shield_icon(self, x: float, y: float, fam: str = "sage") -> None:
        light, _, _, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <path d="M0,-12 L10,-8 V1 C10,7 5,11 0,13 C-5,11 -10,7 -10,1 V-8 Z"
        fill="{light}" stroke="{accent}" stroke-width="1.3"/>
  <path d="M-4,0 L-1,3.5 L4.5,-3" fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
</g>'''
        )

    def snowflake_icon(self, x: float, y: float, color: str = "#4A729B") -> None:
        self.add(
            f'''<g transform="translate({x},{y})" stroke="{color}" stroke-width="1.2" stroke-linecap="round">
  <line x1="0" y1="-8" x2="0" y2="8"/><line x1="-6.9" y1="-4" x2="6.9" y2="4"/>
  <line x1="-6.9" y1="4" x2="6.9" y2="-4"/>
</g>'''
        )

    def layers_icon(self, x: float, y: float, fam: str = "lav") -> None:
        light, mid, dark, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x},{y})">
  <polygon points="0,3 11,8 0,13 -11,8" fill="{dark}" stroke="{accent}" stroke-width="1"/>
  <polygon points="0,-2 11,3 0,8 -11,3" fill="{mid}" stroke="{accent}" stroke-width="1"/>
  <polygon points="0,-7 11,-2 0,3 -11,-2" fill="{light}" stroke="{accent}" stroke-width="1"/>
</g>'''
        )

    def embed_svg_icon(self, svg_text: str, x: float, y: float, size: float = 24.0, color: str | None = None) -> None:
        """Embed an external vector icon (e.g., from Iconify/yesicon or iconfont.cn) centered at (x, y)."""
        vb_match = re.search(r'viewBox=["\']\s*([-\d.]+)[,\s]+([-\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)["\']', svg_text)
        vx, vy, vw, vh = map(float, vb_match.groups()) if vb_match else (0.0, 0.0, 24.0, 24.0)
        inner = re.sub(r'^.*?<svg[^>]*>', '', svg_text.strip(), count=1, flags=re.S | re.I)
        inner = re.sub(r'</svg>\s*$', '', inner, flags=re.S | re.I)
        if color:
            inner = inner.replace("currentColor", color)
        scale = size / max(vw, vh, 1e-6)
        tx = x - (vx + vw / 2.0) * scale
        ty = y - (vy + vh / 2.0) * scale
        self.add(f'<g transform="translate({tx:.2f},{ty:.2f}) scale({scale:.4f})">{inner}</g>')

    # -------------------- Domain Micro-Visuals --------------------

    def attention_matrix_glyph(
        self,
        x: float,
        y: float,
        n: int = 4,
        cell: float = 11.0,
        fam: str = "lav",
        title: str = "",
        title_size: float = 16.0,
    ) -> None:
        """Render an unfolded multi-head self-attention weight grid centered at (x, y)."""
        light, mid, dark, accent = self.pal[fam]
        total = n * cell
        x0, y0 = x - total / 2.0, y - total / 2.0
        parts = []
        weights = [[0.72, 0.15, 0.42, 0.25], [0.22, 0.85, 0.18, 0.55], [0.40, 0.20, 0.78, 0.30], [0.18, 0.60, 0.28, 0.88]]
        for r in range(n):
            for c in range(n):
                w = weights[r % 4][c % 4]
                fill = accent if w > 0.75 else (dark if w > 0.45 else (mid if w > 0.28 else light))
                parts.append(f'<rect x="{x0 + c * cell:.1f}" y="{y0 + r * cell:.1f}" width="{cell - 1:.1f}" height="{cell - 1:.1f}" rx="1.5" fill="{fill}" opacity="{0.45 + 0.55 * w:.2f}"/>')
        if title:
            parts.append(f'<text x="{x:.1f}" y="{y0 - 6:.1f}" font-size="{title_size}" style="fill: {self.muted};">{escape(title)}</text>')
        self.add("\n".join(parts))

    def decision_tree_glyph(self, x: float, y: float, fam: str = "blue") -> None:
        """Render a compact decision tree with infeasible pruned branches and highlighted feasible optimum."""
        light, fill, dark, accent = self.pal[fam]
        _, sfill, _, saccent = self.pal["sage"]
        _, _, _, caccent = self.pal["coral"]
        self.add(
            f'''<g transform="translate({x},{y})">
  <line x1="0" y1="-20" x2="-24" y2="0" stroke="{self.ink}" stroke-width="1.3"/>
  <line x1="0" y1="-20" x2="24" y2="0" stroke="{self.ink}" stroke-width="1.3"/>
  <line x1="-24" y1="0" x2="-36" y2="22" stroke="{caccent}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <line x1="-24" y1="0" x2="-12" y2="22" stroke="{saccent}" stroke-width="1.6"/>
  <line x1="24" y1="0" x2="12" y2="22" stroke="{self.muted}" stroke-width="1.2"/>
  <line x1="24" y1="0" x2="36" y2="22" stroke="{caccent}" stroke-width="1.2" stroke-dasharray="3 2"/>
  <circle cx="0" cy="-20" r="6" fill="{fill}" stroke="{accent}" stroke-width="1.3"/>
  <circle cx="-24" cy="0" r="5.2" fill="{light}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="24" cy="0" r="5.2" fill="{light}" stroke="{accent}" stroke-width="1.2"/>
  <circle cx="-12" cy="22" r="5.5" fill="{sfill}" stroke="{saccent}" stroke-width="1.6"/>
  <circle cx="12" cy="22" r="4.5" fill="{light}" stroke="{self.muted}" stroke-width="1.1"/>
  <path d="M-39,19 L-33,25 M-33,19 L-39,25" stroke="{caccent}" stroke-width="1.6" stroke-linecap="round"/>
  <path d="M33,19 L39,25 M39,19 L33,25" stroke="{caccent}" stroke-width="1.6" stroke-linecap="round"/>
</g>'''
        )

    def step_penalty_glyph(
        self,
        x: float,
        y: float,
        w: float = 78.0,
        h: float = 44.0,
        fam: str = "coral",
        threshold_label: str = "1.1×",
        font_size: float = 16.0,
    ) -> None:
        """Render a mini coordinate curve showing zero penalty, step jump at 1.1x threshold, and linear excess slope."""
        _, _, _, accent = self.pal[fam]
        x0, y0 = x - w / 2.0, y + h / 2.0
        tx = x0 + w * 0.46
        self.add(
            f'''<g>
  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0 + w:.1f}" y2="{y0:.1f}" stroke="{self.muted}" stroke-width="1.2"/>
  <line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x0:.1f}" y2="{y0 - h:.1f}" stroke="{self.muted}" stroke-width="1.2"/>
  <line x1="{tx:.1f}" y1="{y0:.1f}" x2="{tx:.1f}" y2="{y0 - h + 6:.1f}" stroke="{self.muted}" stroke-width="1" stroke-dasharray="3 2"/>
  <polyline points="{x0 + 2:.1f},{y0 - 2:.1f} {tx:.1f},{y0 - 2:.1f} {tx:.1f},{y0 - 17:.1f} {x0 + w - 4:.1f},{y0 - h + 6:.1f}"
            fill="none" stroke="{accent}" stroke-width="2.1" stroke-linejoin="round"/>
  <circle cx="{tx:.1f}" cy="{y0 - 17:.1f}" r="2.7" fill="{accent}"/>
  <text x="{tx:.1f}" y="{y0 + 17:.1f}" font-size="{font_size}" style="fill: {self.muted};">{escape(threshold_label)}</text>
</g>'''
        )

    def aisle_scene_glyph(self, x: float, y: float, fam: str = "blue") -> None:
        """Render a compact top-down narrow-aisle corridor with racks, mutual-exclusion lock, and two AGVs."""
        _, gfill, _, gaccent = self.pal["grey"]
        _, sfill, _, saccent = self.pal["sage"]
        self.add(
            f'''<g transform="translate({x},{y})">
  <rect x="-46" y="-26" width="92" height="10" rx="2" fill="{gfill}" stroke="{gaccent}" stroke-width="1"/>
  <rect x="-46" y="16" width="92" height="10" rx="2" fill="{gfill}" stroke="{gaccent}" stroke-width="1"/>
  <rect x="-11" y="-9" width="22" height="18" rx="3" fill="{sfill}" stroke="{saccent}" stroke-width="1.2" stroke-dasharray="2.5 2"/>
  <path d="M-4,-1 V-4 A4,4 0 0,1 4,-4 V-1" fill="none" stroke="{saccent}" stroke-width="1.3"/>
  <rect x="-5.5" y="-1" width="11" height="7.5" rx="1.5" fill="{saccent}"/>
</g>'''
        )
        self.agv_icon(x - 30, y, angle_deg=90, highlight=False)
        self.agv_icon(x + 30, y, angle_deg=-90, highlight=True)

    # -------------------- Composite Architectural Primitives --------------------

    def flame_badge(self, x: float, y: float, scale: float = 1.0) -> None:
        """Trainable-parameter warm flame badge (inspired by dual-tower diagrams)."""
        self.add(
            f'''<g transform="translate({x},{y}) scale({scale})">
  <path d="M0,-11 C5,-5 8,0 6.5,5.5 C5.2,9.8 2,11.5 0,11.5 C-4.2,11.5 -7.5,8.2 -7.2,3.5 C-7,-0.8 -3.5,-3 -2.2,-6.8 C-1,-3.8 1,-5.5 0,-11 Z"
        fill="#E6613A" stroke="#B83B18" stroke-width="0.9"/>
  <path d="M0,-3 C2.2,0.5 3.2,3 2.5,5.8 C1.8,8 -1.8,8 -2.5,5.2 C-3,3 -1.2,0.5 0,-3 Z"
        fill="#F6C85F"/>
</g>'''
        )

    def ice_badge(self, x: float, y: float, scale: float = 1.0) -> None:
        """Frozen-parameter frost/ice badge (for target, reference, or behavior networks)."""
        self.add(
            f'''<g transform="translate({x},{y}) scale({scale})">
  <rect x="-10" y="-10" width="20" height="20" rx="4" fill="#DCEFF9" stroke="#4D8FB8" stroke-width="1"/>
  <g stroke="#2F6E96" stroke-width="1.2" stroke-linecap="round">
    <line x1="0" y1="-6.5" x2="0" y2="6.5"/>
    <line x1="-5.6" y1="-3.2" x2="5.6" y2="3.2"/>
    <line x1="-5.6" y1="3.2" x2="5.6" y2="-3.2"/>
  </g>
</g>'''
        )

    def encoder_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        fam: str = "blue",
        status: str | None = None,
        rx: float = 9.0,
        font_size: float = 17.5,
    ) -> None:
        """Soft-tinted architectural module container with faint neural mesh & optional flame/ice badge."""
        light, mid, dark, accent = self.pal[fam]
        parts = [
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{light}" stroke="{accent}" stroke-width="1.2"/>'
        ]
        # Faint bipartite neural mesh inside the module card
        cols = 5
        rows = 2
        xs = [x + w * (0.16 + 0.68 * c / max(cols - 1, 1)) for c in range(cols)]
        ys = [y + h * 0.28, y + h * 0.72]
        for x1 in xs:
            for x2 in xs:
                parts.append(
                    f'<line x1="{x1:.1f}" y1="{ys[0]:.1f}" x2="{x2:.1f}" y2="{ys[1]:.1f}" '
                    f'stroke="{dark}" stroke-width="0.7" opacity="0.28"/>'
                )
        for xi in xs:
            for yi in ys:
                parts.append(f'<circle cx="{xi:.1f}" cy="{yi:.1f}" r="2.8" fill="{mid}" opacity="0.45"/>')
        if title:
            parts.append(
                f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + 6:.1f}" font-size="{font_size}" font-weight="600" fill="{self.ink}">{title}</text>'
            )
        self.add("\n".join(parts))
        if status == "flame":
            self.flame_badge(x + w - 16, y + 16, scale=0.82)
        elif status == "ice":
            self.ice_badge(x + w - 16, y + 16, scale=0.82)

    def chip_row(
        self,
        x: float,
        y: float,
        items: list[tuple[str, str, str]],
        h: float = 32.0,
        gap: float = 7.0,
        default_w: float = 78.0,
        font_size: float = 16.0,
        sub_font_size: float = 14.5,
    ) -> float:
        """Horizontal row of named token/feature chips: items = [(label, fam, sub), ...]. Returns total width."""
        cx = x
        for item in items:
            label, fam = item[0], item[1]
            sub = item[2] if len(item) > 2 else ""
            w = item[3] if len(item) > 3 else default_w
            light, mid, _, accent = self.pal[fam]
            self.add(
                f'<rect x="{cx:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="4" '
                f'fill="{light}" stroke="{accent}" stroke-width="1"/>'
            )
            ty = y + h * (0.46 if sub else 0.65)
            self.add(f'<text x="{cx + w / 2:.1f}" y="{ty:.1f}" font-size="{font_size}">{label}</text>')
            if sub:
                self.add(f'<text x="{cx + w / 2:.1f}" y="{y + h - 4.0:.1f}" font-size="{sub_font_size}" style="fill: {self.muted};">{sub}</text>')
            cx += w + gap
        return max(0.0, cx - x - gap)

    def residual_block_glyph(
        self,
        x: float,
        y: float,
        steps: tuple[str, ...] = ("Linear", "ReLU", "LN"),
        fam: str = "lav",
        w: float = 232.0,
        h: float = 60.0,
        font_size: float = 16.0,
    ) -> None:
        """Soft framed sub-layer sequence with explicit residual skip loop and add node."""
        light, mid, _, accent = self.pal[fam]
        self.add(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{light}" stroke="{accent}" stroke-width="1.1"/>'
        )
        n = len(steps)
        pw = min(56.0, (w - 42.0) / max(n, 1) - 8.0)
        start_x = x + 10.0
        step_dx = (w - 42.0) / max(n, 1)
        cy = y + h * 0.44
        for idx, name in enumerate(steps):
            px = start_x + idx * step_dx
            self.add(
                f'<rect x="{px:.1f}" y="{cy - 14:.1f}" width="{pw:.1f}" height="28" rx="3.5" '
                f'fill="white" stroke="{accent}" stroke-width="1"/>'
            )
            self.add(f'<text x="{px + pw / 2:.1f}" y="{cy + 5.5:.1f}" font-size="{font_size}">{escape(name)}</text>')
            if idx < n - 1:
                self.arrow([(px + pw, cy), (px + step_dx, cy)], color=self.ink)
        # Skip arc along bottom to '+' circle
        add_x = x + w - 16.0
        self.op_circle(add_x, cy, kind="plus", r=8.5)
        self.arrow([(start_x + (n - 1) * step_dx + pw, cy), (add_x - 8.5, cy)], color=self.ink)
        self.add(
            f'<path d="M{x + 5:.1f},{cy:.1f} V{y + h - 6:.1f} H{add_x:.1f} V{cy + 9:.1f}" '
            f'fill="none" stroke="{accent}" stroke-width="1.1" marker-end="url(#arrow)"/>'
        )

    def dim_bracket(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        label: str,
        side: str = "left",
        tick: float = 6.0,
        font_size: float = 16.0,
    ) -> None:
        """Clean engineering span bracket embracing items: side='left' draws '[' facing right."""
        c = self.muted
        if abs(x1 - x2) < 1e-3:
            # side='left' means bracket sits left of the items -> arms point right ('[')
            sx = tick if side == "left" else -tick
            ym = (y1 + y2) / 2.0
            self.add(
                f'<path d="M{x1 + sx:.1f},{y1:.1f} H{x1:.1f} V{y2:.1f} H{x1 + sx:.1f}" '
                f'fill="none" stroke="{c}" stroke-width="1.2"/>'
            )
            if label:
                tx = x1 - 7.0 if side == "left" else x1 + 7.0
                anchor = "end" if side == "left" else "start"
                self.add(
                    f'<text x="{tx:.1f}" y="{ym + 5.5:.1f}" font-size="{font_size}" '
                    f'style="text-anchor: {anchor}; fill: {c};">{label}</text>'
                )
        else:
            # side='top' means bracket sits above the items -> arms point down
            sy = tick if side == "top" else -tick
            xm = (x1 + x2) / 2.0
            self.add(
                f'<path d="M{x1:.1f},{y1 + sy:.1f} V{y1:.1f} H{x2:.1f} V{y2 + sy:.1f}" '
                f'fill="none" stroke="{c}" stroke-width="1.2"/>'
            )
            if label:
                ty = y1 - 8.0 if side == "top" else y1 + 20.0
                self.add(f'<text x="{xm:.1f}" y="{ty:.1f}" font-size="{font_size}" style="fill: {c};">{label}</text>')

    def feature_strip(
        self,
        x: float,
        y: float,
        segments: list[tuple[str, float, str]],
        total_w: float = 420.0,
        h: float = 38.0,
        font_size: float = 16.0,
        brackets: bool = True,
    ) -> float:
        """Contiguous proportional segmented vector strip `[ seg1 | seg2 | ... ]` replacing clipart piles."""
        n = len(segments)
        if n == 0:
            return 0.0
        min_ws: list[float] = []
        for label, _, _ in segments:
            plain = re.sub(r"<[^>]+>", "", label)
            est = sum(font_size * 1.05 if ord(ch) > 127 else font_size * 0.56 for ch in plain)
            min_ws.append(max(44.0, est + 14.0))
        eff_total = max(total_w, sum(min_ws))
        rem = eff_total - sum(min_ws)
        sum_weight = sum(max(w, 0.0) for _, w, _ in segments) or float(n)
        widths = [mw + rem * (max(w, 0.0) / sum_weight) for mw, (_, w, _) in zip(min_ws, segments)]

        pad = 9.0 if brackets else 0.0
        cx = x + pad
        for idx, ((label, _, fam), sw) in enumerate(zip(segments, widths)):
            light, _, _, accent = self.pal[fam]
            self.add(f'<rect x="{cx:.1f}" y="{y:.1f}" width="{sw:.1f}" height="{h:.1f}" fill="{light}"/>')
            if idx > 0:
                self.add(
                    f'<line x1="{cx:.1f}" y1="{y:.1f}" x2="{cx:.1f}" y2="{y + h:.1f}" '
                    f'stroke="{self.ink}" stroke-width="1.0" opacity="0.45"/>'
                )
            self.add(f'<text x="{cx + sw / 2.0:.1f}" y="{y + h * 0.65:.1f}" font-size="{font_size}">{label}</text>')
            cx += sw
        bar_x = x + pad
        self.add(
            f'<rect x="{bar_x:.1f}" y="{y:.1f}" width="{eff_total:.1f}" height="{h:.1f}" rx="3" '
            f'fill="none" stroke="{self.ink}" stroke-width="1.15"/>'
        )
        if brackets:
            bx_r = bar_x + eff_total + 5.0
            bx_l = bar_x - 5.0
            self.add(
                f'<path d="M{bx_l + 6:.1f},{y - 4:.1f} H{bx_l:.1f} V{y + h + 4:.1f} H{bx_l + 6:.1f}" '
                f'fill="none" stroke="{self.ink}" stroke-width="1.4"/>'
            )
            self.add(
                f'<path d="M{bx_r - 6:.1f},{y - 4:.1f} H{bx_r:.1f} V{y + h + 4:.1f} H{bx_r - 6:.1f}" '
                f'fill="none" stroke="{self.ink}" stroke-width="1.4"/>'
            )
        return eff_total + 2.0 * pad

    def section_tab(
        self,
        x: float,
        y: float,
        text: str,
        w: float | None = None,
        h: float = 30.0,
        fam: str = "lav",
        font_size: float = 16.5,
    ) -> float:
        """Deep-accent rounded section badge/tab (e.g., Grounding DINO `1. Model Overall`)."""
        _, _, _, accent = self.pal[fam]
        if w is None:
            plain = re.sub(r"<[^>]+>", "", text)
            est = sum(font_size * 1.05 if ord(ch) > 127 else font_size * 0.58 for ch in plain)
            w = max(96.0, round(est + 24.0, 1))
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="{accent}"/>')
        self.add(
            f'<text x="{x + w / 2.0:.1f}" y="{y + h * 0.68:.1f}" font-size="{font_size}" '
            f'font-weight="600" style="fill: white;">{text}</text>'
        )
        return w

    def divider_line(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        fam: str = "lav",
        w: float = 1.6,
        dash: str = "",
    ) -> None:
        """Clean panel separator line replacing nested dashed prison boxes in zoom layouts."""
        _, _, _, accent = self.pal[fam]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{accent}" stroke-width="{w}" stroke-linecap="round"{da}/>'
        )

    def gradient_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        fam_left: str = "sage",
        fam_right: str = "blue",
        rx: float = 6.0,
        font_size: float = 16.5,
        sub: str = "",
        sub_size: float = 16.0,
    ) -> None:
        """Cross-branch fusion module filled with a smooth left-to-right color gradient."""
        self._grad_counter += 1
        gid = f"grad_{self._grad_counter}"
        c_left = self.pal[fam_left][1]
        c_right = self.pal[fam_right][1]
        self.extra_defs.append(
            f'  <linearGradient id="{gid}" x1="0%" y1="0%" x2="100%" y2="0%">\n'
            f'    <stop offset="0%" stop-color="{c_left}"/>\n'
            f'    <stop offset="100%" stop-color="{c_right}"/>\n'
            f'  </linearGradient>'
        )
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
            f'fill="url(#{gid})" stroke="{self.ink}" stroke-width="1.1"/>'
        )
        if label:
            ly = y + h * (0.44 if sub else 0.58)
            self.add(f'<text x="{x + w / 2.0:.1f}" y="{ly:.1f}" font-size="{font_size}" font-weight="600">{label}</text>')
        if sub:
            self.add(
                f'<text x="{x + w / 2.0:.1f}" y="{y + h * 0.79:.1f}" font-size="{sub_size}" '
                f'style="fill: {self.muted};">{sub}</text>'
            )

    def zoom_callout(
        self,
        src_rect: tuple[float, float, float, float],
        dst_rect: tuple[float, float, float, float],
        fam: str = "apricot",
        opacity: float = 0.28,
    ) -> None:
        """Translucent spotlight trapezoid linking an overview box to an expanded detail panel (renders in background)."""
        sx, sy, sw, sh = src_rect
        dx, dy, dw, dh = dst_rect
        self._grad_counter += 1
        gid = f"zoom_{self._grad_counter}"
        color = self.pal[fam][1]

        if dx >= sx + sw:
            pts = f"{sx + sw:.1f},{sy:.1f} {dx:.1f},{dy:.1f} {dx:.1f},{dy + dh:.1f} {sx + sw:.1f},{sy + sh:.1f}"
            gdir = 'x1="0%" y1="0%" x2="100%" y2="0%"'
        elif dx + dw <= sx:
            pts = f"{sx:.1f},{sy:.1f} {dx + dw:.1f},{dy:.1f} {dx + dw:.1f},{dy + dh:.1f} {sx:.1f},{sy + sh:.1f}"
            gdir = 'x1="100%" y1="0%" x2="0%" y2="0%"'
        elif dy >= sy + sh:
            pts = f"{sx:.1f},{sy + sh:.1f} {sx + sw:.1f},{sy + sh:.1f} {dx + dw:.1f},{dy:.1f} {dx:.1f},{dy:.1f}"
            gdir = 'x1="0%" y1="0%" x2="0%" y2="100%"'
        else:
            pts = f"{sx:.1f},{sy:.1f} {sx + sw:.1f},{sy:.1f} {dx + dw:.1f},{dy + dh:.1f} {dx:.1f},{dy + dh:.1f}"
            gdir = 'x1="0%" y1="100%" x2="0%" y2="0%"'

        self.extra_defs.append(
            f'  <linearGradient id="{gid}" {gdir}>\n'
            f'    <stop offset="0%" stop-color="{color}" stop-opacity="{opacity:.2f}"/>\n'
            f'    <stop offset="100%" stop-color="{color}" stop-opacity="{opacity * 0.35:.2f}"/>\n'
            f'  </linearGradient>'
        )
        self.bg_elements.append(f'<polygon points="{pts}" fill="url(#{gid})"/>')

    def layer_box(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        fam: str = "blue",
        rx: float = 6.0,
        inactive: bool = False,
        font_size: float = 16.0,
    ) -> None:
        """Flat academic layer bar; `inactive=True` renders a ghosted/hatched bypassed layer (BLIP style)."""
        _, fill, dark, _ = self.pal[fam]
        if inactive:
            self.add(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
                f'fill="url(#hatch)" stroke="{dark}" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.78"/>'
            )
            if label:
                self.add(
                    f'<text x="{x + w / 2.0:.1f}" y="{y + h * 0.65:.1f}" font-size="{font_size}" '
                    f'style="fill: {self.muted};" opacity="0.72">{label}</text>'
                )
        else:
            self.add(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
                f'fill="{fill}" stroke="{self.ink}" stroke-width="1.15"/>'
            )
            if label:
                self.add(
                    f'<text x="{x + w / 2.0:.1f}" y="{y + h * 0.65:.1f}" font-size="{font_size}">{label}</text>'
                )

    # -------------------- Multi-Branch, Tensor & System Primitives --------------------

    @staticmethod
    def rich_math(expr: str, font_size: float = 16.5) -> str:
        """Convert lightweight math markup (`_{sub}`, `^{sup}`, `_it{var}`) into librsvg-safe `<tspan dy>` XML.

        Avoids CSS `baseline-shift: sub/super`, which renders inconsistently across librsvg/Inkscape/PPT.
        Examples:
          rich_math("f_{lidar} ∈ R^{128}") -> explicit dy tspan sequence
          rich_math("s_{t}^{ego} ∈ R^{8}") -> stacked sub+sup safe in rsvg-convert
        """
        sub_fs = round(font_size * 0.72, 1)
        sub_dy = round(font_size * 0.22, 1)
        sup_dy = round(-font_size * 0.26, 1)
        tokens = re.split(r"(_\{[^}]+\}|\^\{[^}]+\})", expr)
        out: list[str] = []
        pending_dy = 0.0
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith("_{") and tok.endswith("}"):
                inner = escape(tok[2:-1])
                delta = round(sub_dy - pending_dy, 1)
                it_attr = ' class="it"' if len(inner) == 1 and inner.isalpha() else ""
                out.append(f'<tspan font-size="{sub_fs}"{it_attr} dy="{delta}">{inner}</tspan>')
                pending_dy = sub_dy
            elif tok.startswith("^{") and tok.endswith("}"):
                inner = escape(tok[2:-1])
                delta = round(sup_dy - pending_dy, 1)
                out.append(f'<tspan font-size="{sub_fs}" dy="{delta}">{inner}</tspan>')
                pending_dy = sup_dy
            else:
                reset = f' dy="{round(-pending_dy, 1)}"' if abs(pending_dy) > 1e-6 else ""
                out.append(f"<tspan{reset}>{escape(tok)}</tspan>")
                pending_dy = 0.0
        if abs(pending_dy) > 1e-6:
            out.append(f'<tspan dy="{round(-pending_dy, 1)}"></tspan>')
        return "".join(out)

    def inline_odot(self, cx: float, cy: float, r: float = 5.5, color: str | None = None) -> None:
        """Crisp inline vector Hadamard symbol `⊙` (prevents ugly font fallback of Unicode `⊙` in PDF)."""
        c = color or self.ink
        self.add(
            f'<g><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width="1.25"/>'
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r * 0.33:.1f}" fill="{c}"/></g>'
        )

    def lane_divider(
        self,
        x1: float,
        y: float,
        x2: float,
        color: str = "#E8EEF4",
        dash: str = "3 3",
    ) -> None:
        """Whisper-light internal horizontal lane separator inside a multi-branch zone (no nested boxes)."""
        self.add(
            f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" '
            f'stroke="{color}" stroke-width="0.9" stroke-dasharray="{dash}"/>'
        )

    def vertical_layer_slab(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        label: str,
        fam: str = "blue",
        shade: int = 1,
        font_size: float = 16.5,
        bold: bool = False,
        rx: float = 4.0,
    ) -> None:
        """Compact vertical rotated-text layer slab (`shade`: 0=light, 1=mid, 2=dark within palette family)."""
        light, mid, dark, accent = self.pal[fam]
        fills = (light, mid, dark)
        fill = fills[max(0, min(2, shade))]
        cx, cy = x + w / 2.0, y + h / 2.0
        fw = ' font-weight="600"' if bold else ""
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
            f'fill="{fill}" stroke="{accent}" stroke-width="1.2"/>'
        )
        if label:
            self.add(
                f'<g transform="rotate(-90 {cx:.1f} {cy:.1f})">'
                f'<text x="{cx:.1f}" y="{cy + font_size * 0.33:.1f}" font-size="{font_size}"{fw} '
                f'style="fill: {self.ink};">{label}</text></g>'
            )

    def layer_stack(
        self,
        x: float,
        cy: float,
        labels: list[str],
        w: float = 34.0,
        gap: float = 6.0,
        base_h: float = 132.0,
        taper: float = 4.0,
        fam: str = "blue",
        font_size: float = 16.5,
        bold: bool = False,
    ) -> float:
        """Tapered progressive-shade stack of vertical Conv/MLP layer slabs. Returns right-most x coordinate."""
        cx = x
        n = max(1, len(labels))
        for idx, lbl in enumerate(labels):
            h = max(56.0, base_h - idx * taper)
            shade = min(2, int(round(idx * 2.0 / max(1, n - 1)))) if n > 1 else 1
            self.vertical_layer_slab(
                cx, cy - h / 2.0, w, h, lbl, fam=fam, shade=shade, font_size=font_size, bold=bold
            )
            cx += w + gap
        return cx - gap

    def concat_bar(
        self,
        x: float,
        y: float,
        segments: list[tuple[float, str]],
        w: float = 20.0,
        total_h: float = 226.0,
        title: str = "",
        font_size: float = 16.5,
    ) -> None:
        """Slender vertical concatenation bar whose segment heights scale proportionally to real dimensions.

        segments: [(dim_or_weight, fam), ...], e.g. [(128, 'blue'), (64, 'sage'), (64, 'apricot'), (8, 'grey')].
        """
        total_dim = sum(max(d, 0.0) for d, _ in segments) or 1.0
        if title:
            self.add(
                f'<text x="{x + w / 2.0:.1f}" y="{y - 10:.1f}" font-size="{font_size}" '
                f'font-weight="600" style="fill: {self.ink};">{title}</text>'
            )
        cy = y
        n = len(segments)
        for idx, (dim, fam) in enumerate(segments):
            sh = max(10.0, total_h * (dim / total_dim))
            if idx == n - 1:
                sh = max(8.0, y + total_h - cy)
            _, fill, _, accent = self.pal[fam]
            rx = "2" if idx in (0, n - 1) else "0"
            self.add(
                f'<rect x="{x:.1f}" y="{cy:.1f}" width="{w:.1f}" height="{sh:.1f}" rx="{rx}" '
                f'fill="{fill}" stroke="{accent}" stroke-width="1.0"/>'
            )
            cy += sh

    def padded_vector_strip(
        self,
        x: float,
        y: float,
        segments: list[tuple[float, str]],
        h: float = 26.0,
    ) -> float:
        """Compact multi-segment vector strip; use `fam='pad'` for diagonal-hatched zero-padded tail."""
        cx = x
        n = len(segments)
        for idx, (sw, fam) in enumerate(segments):
            rx = "2" if idx in (0, n - 1) else "0"
            if fam == "pad":
                self.add(
                    f'<rect x="{cx:.1f}" y="{y:.1f}" width="{sw:.1f}" height="{h:.1f}" rx="{rx}" '
                    f'fill="url(#diagHatch)" stroke="#9AA6B2" stroke-width="1.0"/>'
                )
            else:
                light, _, _, accent = self.pal[fam]
                self.add(
                    f'<rect x="{cx:.1f}" y="{y:.1f}" width="{sw:.1f}" height="{h:.1f}" rx="{rx}" '
                    f'fill="{light}" stroke="{accent}" stroke-width="1.0"/>'
                )
            cx += sw
        return cx

    def token_cells(
        self,
        x: float,
        y: float,
        families: list[str],
        cell_w: float = 23.5,
        h: float = 22.0,
        gap: float = 1.5,
        rx: float = 2.5,
    ) -> float:
        """Horizontal row of discrete color-coded scalar cells (e.g., low-dim ego state vector)."""
        cx = x
        for fam in families:
            if fam == "pad":
                fill, stroke = "url(#diagHatch)", "#9AA6B2"
            else:
                light, mid, _, accent = self.pal[fam]
                fill = mid if fam == "grey" else light
                stroke = accent
            self.add(
                f'<rect x="{cx:.1f}" y="{y:.1f}" width="{cell_w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="1.0"/>'
            )
            cx += cell_w + gap
        return cx - gap if families else x

    def padded_matrix_grid(
        self,
        x: float,
        y: float,
        rows: int = 5,
        cols: int = 5,
        active_rows: int = 3,
        fam: str = "apricot",
        cell_w: float = 24.0,
        cell_h: float = 9.4,
        gap_x: float = 1.5,
        gap_y: float = 1.8,
    ) -> tuple[float, float]:
        """Compact row-padded matrix (active rows pastel, trailing padded rows diagonal-hatched without `0` clutter)."""
        _, mid, _, _ = self.pal[fam]
        for r in range(rows):
            ry = y + r * (cell_h + gap_y)
            is_active = r < active_rows
            for c in range(cols):
                rx_pos = x + c * (cell_w + gap_x)
                if is_active:
                    self.add(
                        f'<rect x="{rx_pos:.1f}" y="{ry:.1f}" width="{cell_w:.1f}" height="{cell_h:.1f}" rx="1.5" '
                        f'fill="{mid}" stroke="white" stroke-width="0.8"/>'
                    )
                else:
                    self.add(
                        f'<rect x="{rx_pos:.1f}" y="{ry:.1f}" width="{cell_w:.1f}" height="{cell_h:.1f}" rx="1.5" '
                        f'fill="url(#diagHatch)" stroke="#CBD2D9" stroke-width="0.7"/>'
                    )
        total_w = cols * cell_w + max(0, cols - 1) * gap_x
        total_h = rows * cell_h + max(0, rows - 1) * gap_y
        return total_w, total_h

    def distribution_curve_glyph(
        self,
        x: float,
        y: float,
        w: float = 118.0,
        h: float = 48.0,
        fam_a: str = "blue",
        fam_b: str = "apricot",
    ) -> None:
        """Dual overlapping translucent continuous density curves (Beta / Gaussian policy head visual)."""
        la, _, _, aa = self.pal[fam_a]
        lb, _, _, ab = self.pal[fam_b]
        by = y + h
        self.add(
            f'''<g>
  <line x1="{x:.1f}" y1="{by:.1f}" x2="{x + w:.1f}" y2="{by:.1f}" stroke="#7B858F" stroke-width="1.0"/>
  <path d="M{x + 4:.1f},{by:.1f} C{x + w*0.12:.1f},{by - h*0.75:.1f} {x + w*0.41:.1f},{by - h*0.92:.1f} {x + w*0.59:.1f},{by - h*0.46:.1f} C{x + w*0.73:.1f},{by - h*0.17:.1f} {x + w*0.86:.1f},{by - h*0.04:.1f} {x + w - 4:.1f},{by:.1f}"
        fill="{la}" fill-opacity="0.72" stroke="{aa}" stroke-width="1.5"/>
  <path d="M{x + 4:.1f},{by:.1f} C{x + w*0.24:.1f},{by - h*0.08:.1f} {x + w*0.47:.1f},{by - h*0.54:.1f} {x + w*0.68:.1f},{by - h*0.83:.1f} C{x + w*0.81:.1f},{by - h*1.0:.1f} {x + w*0.92:.1f},{by - h*0.58:.1f} {x + w - 4:.1f},{by:.1f}"
        fill="{lb}" fill-opacity="0.55" stroke="{ab}" stroke-width="1.4"/>
</g>'''
        )

    def head_card(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        fam: str = "blue",
        dashed: bool = False,
        subtitle: str = "",
        badge: str = "",
        badge_fam: str = "sage",
        rx: float = 8.0,
        title_size: float = 17.0,
        body_size: float = 16.5,
    ) -> None:
        """Deployable (solid tinted) vs training-only (`dashed=True`, pure white) output head card."""
        light, mid, dark, accent = self.pal[fam]
        fill = "#FFFFFF" if dashed else light
        stroke = dark if dashed else accent
        da = ' stroke-dasharray="5 3"' if dashed else ""
        self.add(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx:.1f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.25"{da}/>'
        )
        cx = x + w / 2.0
        self.add(
            f'<text x="{cx:.1f}" y="{y + 27:.1f}" font-size="{title_size}" font-weight="600" '
            f'style="fill: {accent};">{title}</text>'
        )
        if subtitle:
            self.add(
                f'<text x="{cx:.1f}" y="{y + 51:.1f}" font-size="{body_size}" '
                f'style="fill: {self.muted};">{subtitle}</text>'
            )
            self.add(
                f'<line x1="{x + 12:.1f}" y1="{y + 62:.1f}" x2="{x + w - 12:.1f}" y2="{y + 62:.1f}" '
                f'stroke="{mid}" stroke-width="0.9"/>'
            )
        if badge:
            bl, _, bd, ba = self.pal[badge_fam]
            bh = 30.0
            by = y + h - bh - 10.0
            self.add(
                f'<rect x="{x + 12:.1f}" y="{by:.1f}" width="{w - 24:.1f}" height="{bh:.1f}" rx="6" '
                f'fill="{bl}" stroke="{bd}" stroke-width="1.05"/>'
            )
            self.add(
                f'<text x="{cx:.1f}" y="{by + 21:.1f}" font-size="{body_size}" font-weight="600" '
                f'style="fill: {ba};">{badge}</text>'
            )

    def legend_bar(
        self,
        y: float,
        items: list[tuple],
        x_start: float = 20.0,
        x_end: float | None = None,
        font_size: float = 16.5,
    ) -> None:
        """Full-width bottom horizontal legend bar separated by a clean hairline rule.

        Each item is either:
          - ("op", "dot"|"plus"|"C"|"mul", label)
          - ("arrow", fam_or_hex, dash_str, label)
        """
        xe = float(x_end if x_end is not None else self.width - 20.0)
        self.add(f'<line x1="{x_start:.1f}" y1="{y:.1f}" x2="{xe:.1f}" y2="{y:.1f}" stroke="#DDE4EC" stroke-width="1.0"/>')
        if not items:
            return
        cy = y + 22.0
        span = (xe - x_start - 16.0) / len(items)
        marker_map = {
            "blue": "arrow-blue",
            "sage": "arrow-sage",
            "apricot": "arrow-orange",
            "coral": "arrow-coral",
            "lav": "arrow-lav",
        }
        for idx, item in enumerate(items):
            ix = x_start + 16.0 + idx * span
            kind = item[0]
            if kind == "op":
                _, op_kind, label = item
                self.op_circle(ix + 10.5, cy, kind=op_kind, r=10.5)
                self.add(
                    f'<text x="{ix + 28:.1f}" y="{cy + 5.5:.1f}" font-size="{font_size}" '
                    f'style="text-anchor: start; fill: {self.ink};">{label}</text>'
                )
            elif kind == "arrow":
                _, fam_or_col, dash, label = item
                if fam_or_col in self.pal:
                    color = self.pal[fam_or_col][3]
                    marker = marker_map.get(fam_or_col, "arrow")
                else:
                    color = fam_or_col
                    marker = "arrow"
                self.arrow([(ix, cy), (ix + 34.0, cy)], color=color, w=1.65, dash=dash, marker=marker)
                self.add(
                    f'<text x="{ix + 42:.1f}" y="{cy + 5.5:.1f}" font-size="{font_size}" '
                    f'style="text-anchor: start; fill: {self.ink};">{label}</text>'
                )

    # -------------------- System Architecture Semantic Icons --------------------

    def db_cylinder_icon(self, x: float, y: float, w: float = 26.0, h: float = 28.0, fam: str = "sage") -> None:
        """Standard vector database cylinder icon (SQLite / archival storage / telemetry DB)."""
        light, mid, _, accent = self.pal[fam]
        rx, ry = w / 2.0, h * 0.16
        top_y = y - h / 2.0 + ry
        bot_y = y + h / 2.0 - ry
        self.add(
            f'''<g>
  <path d="M{x - rx:.1f},{top_y:.1f} V{bot_y:.1f} A{rx:.1f},{ry:.1f} 0 0,0 {x + rx:.1f},{bot_y:.1f} V{top_y:.1f} Z"
        fill="{light}" stroke="{accent}" stroke-width="1.25"/>
  <ellipse cx="{x:.1f}" cy="{top_y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{mid}" stroke="{accent}" stroke-width="1.25"/>
  <path d="M{x - rx:.1f},{(top_y + bot_y)/2:.1f} A{rx:.1f},{ry:.1f} 0 0,0 {x + rx:.1f},{(top_y + bot_y)/2:.1f}"
        fill="none" stroke="{accent}" stroke-width="1.0" opacity="0.7"/>
</g>'''
        )

    def monitor_icon(self, x: float, y: float, w: float = 28.0, h: float = 20.0, fam: str = "blue") -> None:
        """Clean display / dashboard monitor icon for UI & visualization layers."""
        light, mid, _, accent = self.pal[fam]
        x0, y0 = x - w / 2.0, y - h / 2.0 - 2.0
        self.add(
            f'''<g>
  <rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2.5" fill="{light}" stroke="{accent}" stroke-width="1.25"/>
  <polyline points="{x0 + 4:.1f},{y0 + h - 5:.1f} {x0 + w*0.35:.1f},{y0 + h*0.45:.1f} {x0 + w*0.62:.1f},{y0 + h*0.65:.1f} {x0 + w - 4:.1f},{y0 + 5:.1f}"
            fill="none" stroke="{accent}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="{x:.1f}" y1="{y0 + h:.1f}" x2="{x:.1f}" y2="{y0 + h + 4.5:.1f}" stroke="{accent}" stroke-width="1.3"/>
  <line x1="{x - 6:.1f}" y1="{y0 + h + 4.5:.1f}" x2="{x + 6:.1f}" y2="{y0 + h + 4.5:.1f}" stroke="{accent}" stroke-width="1.4" stroke-linecap="round"/>
</g>'''
        )

    def cycle_loop_icon(self, x: float, y: float, r: float = 11.5, fam: str = "apricot") -> None:
        """Dual-arc closed-loop timing icon (e.g., 20 Hz scheduler <-> 240 Hz physics loop)."""
        light, _, _, accent = self.pal[fam]
        self.add(
            f'''<g transform="translate({x:.1f},{y:.1f})">
  <circle cx="0" cy="0" r="{r + 2:.1f}" fill="{light}" opacity="0.55"/>
  <path d="M{-r*0.75:.1f},{-r*0.25:.1f} A{r:.1f},{r:.1f} 0 0,1 {r*0.75:.1f},{-r*0.25:.1f}"
        fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/>
  <polygon points="{r*0.75 + 2.5:.1f},{-r*0.25 + 1.5:.1f} {r*0.75 - 3.0:.1f},{-r*0.25 - 3.5:.1f} {r*0.75 + 2.5:.1f},{-r*0.25 - 4.0:.1f}" fill="{accent}"/>
  <path d="M{r*0.75:.1f},{r*0.25:.1f} A{r:.1f},{r:.1f} 0 0,1 {-r*0.75:.1f},{r*0.25:.1f}"
        fill="none" stroke="{accent}" stroke-width="1.5" stroke-linecap="round"/>
  <polygon points="{-r*0.75 - 2.5:.1f},{r*0.25 - 1.5:.1f} {-r*0.75 + 3.0:.1f},{r*0.25 + 3.5:.1f} {-r*0.75 - 2.5:.1f},{r*0.25 + 4.0:.1f}" fill="{accent}"/>
</g>'''
        )

    def build(self) -> str:
        _, _, _, accent_orange = self.pal["apricot"]
        _, _, _, accent_sage = self.pal["sage"]
        _, _, _, accent_coral = self.pal["coral"]
        _, _, _, accent_blue = self.pal["blue"]
        _, _, _, accent_lav = self.pal["lav"]
        extra_defs_block = ("\n" + "\n".join(self.extra_defs)) if self.extra_defs else ""
        header = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{self.ink}"/>
  </marker>
  <marker id="arrow-orange" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{accent_orange}"/>
  </marker>
  <marker id="arrow-sage" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{accent_sage}"/>
  </marker>
  <marker id="arrow-blue" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{accent_blue}"/>
  </marker>
  <marker id="arrow-coral" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{accent_coral}"/>
  </marker>
  <marker id="arrow-lav" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M0 1 L9 5 L0 9 Z" fill="{accent_lav}"/>
  </marker>
  <pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse">
    <path d="M 16 0 L 0 0 0 16" fill="none" stroke="#E9EEF2" stroke-width="0.8"/>
  </pattern>
  <pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse">
    <rect width="7" height="7" fill="#F4F6F8"/>
    <path d="M-1 1 L1 -1 M0 7 L7 0 M6 8 L8 6" stroke="#CBD2D9" stroke-width="0.9"/>
  </pattern>
  <pattern id="diagHatch" width="6" height="6" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
    <rect width="6" height="6" fill="#EEF1F4"/>
    <line x1="0" y1="0" x2="0" y2="6" stroke="#9AA6B2" stroke-width="1.25"/>
  </pattern>{extra_defs_block}
</defs>
<style>
  text {{ font-family: "Times New Roman", "SimSun", "Songti SC", serif; fill: {self.ink}; text-anchor: middle; }}
  .cn {{ font-family: "SimSun", "Songti SC", serif; }}
  .it {{ font-style: italic; }}
  .sub {{ font-size: 72%; baseline-shift: sub; }}
  .sup {{ font-size: 72%; baseline-shift: super; }}
  .muted {{ fill: {self.muted}; }}
</style>
<rect width="{self.width}" height="{self.height}" fill="white"/>'''
        return "\n".join([header, *self.bg_elements, *self.elements, "</svg>"])
