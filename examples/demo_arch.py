"""Minimal working example demonstrating `scripts/svg_primitives.py`."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from svg_primitives import SvgCanvas  # noqa: E402


def build_demo() -> str:
    c = SvgCanvas(width=920, height=380, palette="nordic")

    # Left input arena (unboxed)
    c.add('<rect x="20" y="34" width="160" height="160" rx="8" fill="url(#grid)" stroke="#D5DCE3"/>')
    c.agv_icon(68, 92, angle_deg=30, highlight=True)
    c.agv_icon(126, 138, angle_deg=-25, highlight=False)
    c.beacon_icon(142, 68)
    c.add('<text x="100" y="218" font-size="16"><tspan class="cn">局部观测输入</tspan></text>')

    # Upper zone: execution branch (pure white inside!)
    c.zone_box(210, 20, 470, 165, '<tspan class="cn">局部执行支路 · 训练与部署</tspan>', color="#C97A3D", title_color="#9D5824")
    c.arrow([(180, 114), (242, 114)])
    c.mlp_glyph(272, 114, layers=(3, 4, 3), fam="sage")
    c.arrow([(304, 114), (342, 114)], color="#417E66", marker="arrow-sage")
    c.slab_stack(346, 92, [("blue", "o"), ("apricot", "g"), ("sage", "e")], w=16, h=42)
    c.arrow([(410, 114), (442, 114)])
    c.cube3d(446, 89, 70, 48, fam="blue", label="GRU", sub="hᵢᵗ")
    c.arrow([(528, 114), (562, 114)])
    c.bar_spectrum(566, 94, [18, 28, 36, 22], highlight_idx=[2], baseline_h=38)

    # Lower zone: centralized critic (pure white inside!)
    c.zone_box(210, 204, 470, 156, '<tspan class="cn">集中式评价支路 · 仅训练</tspan>', color="#6E92B8", title_color="#3D6187")
    c.matrix_grid(236, 256, rows=2, cols=3, fam="sage", cell=20)
    c.arrow([(312, 278), (350, 278)])
    c.graph_attn_glyph(356, 253, fam="sage")
    c.arrow([(446, 278), (484, 278)])
    c.cube3d(488, 255, 86, 44, fam="lav", label='<tspan class="it">Q</tspan><tspan class="sub">tot</tspan>')

    # Merged orthogonal bus into loss badge
    c.merge_bus([(610, 114), (584, 277)], bus_x=712, target=(748, 185))
    c.add('<rect x="750" y="160" width="142" height="50" rx="10" fill="#EBF5F0" stroke="#417E66" stroke-width="1.2"/>')
    c.add('<text x="821" y="191" font-size="17"><tspan class="cn">联合损失</tspan> <tspan class="it">L</tspan></text>')

    return c.build()


if __name__ == "__main__":
    out = Path(__file__).with_suffix(".svg")
    out.write_text(build_demo(), encoding="utf-8")
    print("Wrote", out)
