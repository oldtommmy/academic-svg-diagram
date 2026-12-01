"""Runnable 3-column multi-branch heterogeneous encoder -> gated fusion -> dual head demo.

Showcases Archetype 7 primitives:
- `zone_box(..., header_style="accent_bar")`
- `lane_divider()`, `layer_stack()`, `vertical_layer_slab()`
- `padded_vector_strip()`, `padded_matrix_grid()`, `token_cells()`
- `concat_bar()`, `distribution_curve_glyph()`, `head_card(..., dashed=...)`
- `rich_math()`, `inline_odot()`, `legend_bar()`
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from svg_primitives import SvgCanvas  # noqa: E402


def build_demo() -> str:
    c = SvgCanvas(width=1000, height=588, palette="nordic")

    # ---- Column 1: Multi-Branch Heterogeneous Encoder ----
    c.zone_box(
        20, 20, 464, 504,
        '<tspan class="cn">多分支异构特征编码</tspan>',
        color="#6E94BC", title_color="#2C5278", accent_color="#4A729B",
        rx=11, title_size=17.5, header_style="accent_bar",
    )

    # Lane 1: 1D Sensor Profile -> Tapered Conv Stack -> Flat+FC+LN
    c.add('<rect x="32" y="78" width="110" height="98" rx="7" fill="#F3F8FC" stroke="#8BAED4" stroke-width="1.15"/>')
    c.add(
        f'<text x="87" y="101" font-size="16.5" font-weight="600" style="fill: #2C5278;">'
        f'<tspan class="cn">传感序列</tspan>{c.rich_math(" x_{t}", 16.5)}</text>'
    )
    c.bar_spectrum(44, 112, [9, 16, 23, 18, 11, 7, 15, 24, 19, 10], fam_lo="blue", bar_w=6.2, gap=2.5, baseline_h=30)
    c.add('<text x="87" y="166" font-size="16.5" style="fill: #5E6A75;">1×72×1</text>')
    c.arrow([(142, 127), (160, 127)], color="#4A729B", w=1.6, marker="arrow-blue")

    right_x = c.layer_stack(
        162, 127,
        ["5×3 c=4 s=[1,1]", "5×3 c=16 s=[2,1]", "5×3 c=16 s=[2,2]"],
        w=34, gap=6, base_h=126, taper=4, fam="blue", font_size=16.5,
    )
    c.add('<text x="219" y="212" font-size="16.5" style="fill: #5E6A75;">Conv · ELU</text>')
    c.arrow([(right_x, 127), (right_x + 18, 127)], color="#4A729B", w=1.6, marker="arrow-blue")
    c.vertical_layer_slab(right_x + 20, 72, 36, 110, "Flat+FC+LN", fam="apricot", shade=0, font_size=16.5, bold=True)
    c.arrow([(right_x + 56, 127), (558, 127)], color="#4A729B", w=1.75, marker="arrow-blue")
    c.add(
        f'<text x="415" y="115" font-size="16.5" font-weight="600" style="fill: #2C5278;">'
        f'{c.rich_math("f_{obs} ∈ R^{128}", 16.5)}</text>'
    )

    # Lane 2: Task Condition -> Padded Vector Strip -> 2-layer MLP
    c.lane_divider(34, 226, 470)
    c.add(
        f'<text x="114" y="252" font-size="16.5" font-weight="600" style="fill: #265C47;">'
        f'<tspan class="cn">任务条件</tspan>{c.rich_math(" c_{t} ∈ R^{128}", 16.5)}</text>'
    )
    end_v = c.padded_vector_strip(34, 263, [(38, "blue"), (38, "sage"), (24, "apricot"), (60, "pad")], h=26)
    c.add('<text x="114" y="309" font-size="16.5" style="fill: #5E6A75;"><tspan class="cn">目标 · 阶段 · 零填充</tspan></text>')
    c.arrow([(end_v + 2, 276), (218, 276)], color="#417E66", w=1.6, marker="arrow-sage")
    c.add(f'<text x="265" y="244" font-size="16.5" style="fill: #5E6A75;">{c.rich_math("MLP_{task}", 16.5)}</text>')
    c.vertical_layer_slab(220, 254, 36, 72, "128→128", fam="sage", shade=0, font_size=16.5)
    c.arrow([(256, 290), (272, 290)], color="#417E66", w=1.4, marker="arrow-sage")
    c.vertical_layer_slab(274, 256, 36, 68, "128→64", fam="sage", shade=1, font_size=16.5)
    c.add(
        f'<text x="415" y="278" font-size="16.5" font-weight="600" style="fill: #265C47;">'
        f'{c.rich_math("z_{task} ∈ R^{64}", 16.5)}</text>'
    )

    # Lane 3: Dynamic Neighbors -> Row-Padded Matrix -> 2-layer MLP
    c.lane_divider(34, 338, 470)
    c.add(
        f'<text x="114" y="362" font-size="16.5" font-weight="600" style="fill: #8F4C1E;">'
        f'<tspan class="cn">邻域实体</tspan>{c.rich_math(" d_{t} (5×10)", 16.5)}</text>'
    )
    c.padded_matrix_grid(52, 372, rows=5, cols=5, active_rows=3, fam="apricot")
    c.arrow([(192, 398), (218, 398)], color="#B86B35", w=1.6, marker="arrow-orange")
    c.add('<text x="265" y="356" font-size="16.5" style="fill: #5E6A75;">Flat + ELU</text>')
    c.vertical_layer_slab(220, 363, 36, 70, "50→128", fam="apricot", shade=0, font_size=16.5)
    c.arrow([(256, 398), (272, 398)], color="#B86B35", w=1.4, marker="arrow-orange")
    c.vertical_layer_slab(274, 365, 36, 66, "128→64", fam="apricot", shade=1, font_size=16.5)
    c.add(
        f'<text x="415" y="386" font-size="16.5" font-weight="600" style="fill: #8F4C1E;">'
        f'{c.rich_math("f_{nbr} ∈ R^{64}", 16.5)}</text>'
    )

    # Lane 4: Ego State -> Discrete Color Cells -> Direct Bypass
    c.lane_divider(34, 444, 470)
    c.add(
        f'<text x="135" y="466" font-size="16.5" font-weight="600" style="fill: #3E4D5C;">'
        f'<tspan class="cn">本体状态</tspan>{c.rich_math(" s_{t}^{ego} ∈ R^{8}", 16.5)}</text>'
    )
    end_cells = c.token_cells(36, 476, ["blue", "blue", "blue", "sage", "apricot", "grey", "grey", "grey"])
    c.add('<text x="135" y="516" font-size="16.5" style="fill: #5E6A75;"><tspan class="cn">位置 · 朝向 · 速度</tspan></text>')
    c.add('<text x="378" y="476" font-size="16.5" style="fill: #5E6A75;"><tspan class="cn">无编码直连</tspan></text>')

    # ---- Column 2: Gated Residual Fusion ----
    c.zone_box(
        498, 20, 286, 504,
        '<tspan class="cn">门控残差融合</tspan>',
        color="#6FA38E", title_color="#265C47", accent_color="#417E66",
        rx=11, title_size=17.5, header_style="accent_bar",
    )
    c.add('<circle cx="520" cy="127" r="2.8" fill="#417E66"/>')
    c.arrow([(520, 127), (520, 86), (632, 86), (632, 112)], color="#417E66", w=1.6, marker="arrow-sage")
    c.add(
        f'<text x="550" y="75" font-size="16.5" font-weight="600" style="fill: #265C47;">'
        f'{c.rich_math("(1+g_{t})", 16.5)}</text>'
    )
    c.inline_odot(587, 70, r=5.2, color="#265C47")
    c.add(
        f'<text x="613" y="75" font-size="16.5" font-weight="600" style="fill: #265C47;">'
        f'{c.rich_math("f_{obs}", 16.5)}</text>'
    )

    c.op_circle(574, 127, kind="dot", r=13.0)
    c.arrow([(587, 127), (617, 127)], color="#417E66", w=1.6, marker="arrow-sage")
    c.op_circle(632, 127, kind="plus", r=13.0)

    c.arrow([(310, 290), (648, 290)], color="#417E66", w=1.65, marker="")
    c.add('<circle cx="574" cy="290" r="3.0" fill="#417E66"/>')
    c.arrow([(574, 290), (574, 244)], color="#417E66", w=1.6, marker="arrow-sage")
    c.add('<rect x="510" y="176" width="128" height="66" rx="7" fill="#EFF7F3" stroke="#417E66" stroke-width="1.25"/>')
    c.add(
        f'<text x="574" y="202" font-size="16.5" font-weight="600" style="fill: #265C47;">'
        f'{c.rich_math("W_{1}·ELU→W_{2}·σ", 16.5)}</text>'
    )
    c.add(f'<text x="574" y="229" font-size="16.5" style="fill: #5E6A75;">{c.rich_math("W_{2}=0, b_{2}=-5", 16.5)}</text>')
    c.arrow([(574, 176), (574, 142)], color="#417E66", w=1.6, marker="arrow-sage")
    c.add(f'<text x="556" y="165" font-size="16.5" font-weight="600" style="fill: #265C47;">{c.rich_math("g_{t}", 16.5)}</text>')

    # 4-way merge into C -> proportional concat bar -> shared MLP
    c.arrow([(645, 127), (674, 127), (674, 282)], color="#4A729B", w=1.65, marker="arrow-blue")
    c.arrow([(648, 290), (648, 292), (659, 292)], color="#417E66", w=1.65, marker="arrow-sage")
    c.arrow([(310, 398), (648, 398), (648, 302), (659, 302)], color="#B86B35", w=1.65, marker="arrow-orange")
    c.arrow([(end_cells + 2, 487), (674, 487), (674, 314)], color="#5E6A75", w=1.65, marker="arrow")
    c.op_circle(674, 298, kind="C", r=14.0)
    c.arrow([(688, 298), (700, 298)], w=1.5, marker="")

    c.concat_bar(702, 186, [(128, "blue"), (64, "sage"), (64, "apricot"), (8, "grey")], w=20, total_h=224, title="264D")
    c.arrow([(722, 298), (736, 298)], w=1.55, marker="arrow")
    c.vertical_layer_slab(738, 211, 36, 174, "MLP 256→256 · ELU", fam="apricot", shade=1, font_size=16.5, bold=True)
    c.add(
        f'<text x="744" y="438" font-size="16.5" font-weight="600" style="fill: #8F4C1E;">'
        f'{c.rich_math("h_{t} ∈ R^{256}", 16.5)}</text>'
    )

    # ---- Column 3: Deployable Actor & Training-Only Critic Heads ----
    c.zone_box(
        802, 20, 178, 504,
        '<tspan class="cn">策略与价值头</tspan>',
        color="#9B8BB8", title_color="#4E4275", accent_color="#665897",
        rx=11, title_size=17.5, header_style="accent_bar",
    )
    c.arrow([(774, 298), (792, 298)], w=1.7, marker="")
    c.add('<circle cx="792" cy="298" r="2.8" fill="#2B343D"/>')
    c.arrow([(792, 298), (792, 192), (812, 192)], color="#4A729B", w=1.7, marker="arrow-blue")
    c.arrow([(792, 298), (792, 426), (812, 426)], color="#665897", w=1.55, dash="5 3", marker="arrow-lav")

    # Solid tinted deployable head
    c.head_card(
        814, 70, 154, 246,
        title='Actor <tspan class="cn">策略头</tspan>',
        fam="blue", dashed=False, subtitle="FC(256→6)", badge="→ Safety Filter", badge_fam="sage",
    )
    c.distribution_curve_glyph(832, 144, w=118, h=46, fam_a="blue", fam_b="apricot")
    c.add(f'<text x="891" y="216" font-size="16.5">{c.rich_math("u_{t} ~ Beta(α,β)", 16.5)}</text>')
    c.add(
        f'<text x="891" y="256" font-size="16.5" font-weight="600" style="fill: #2C5278;">'
        f'{c.rich_math("a_{t} ∈ [-1,1]^{3}", 16.5)}</text>'
    )

    # Dashed pure-white training-only head
    c.head_card(
        814, 344, 154, 162,
        title='Critic <tspan class="cn">价值头</tspan>',
        fam="lav", dashed=True, subtitle='<tspan class="cn">仅训练期使用</tspan>',
    )
    c.add('<text x="891" y="434" font-size="16.5">FC(256→1)</text>')
    c.add('<text x="891" y="460" font-size="16.5" style="fill: #5E6A75;">ValueNorm</text>')
    c.add(
        f'<text x="891" y="489" font-size="16.5" font-weight="600" style="fill: #564782;">'
        f'{c.rich_math("V_{φ}(s_{t})", 16.5)}</text>'
    )

    # ---- Full-Width Bottom Legend Bar ----
    c.legend_bar(
        540,
        [
            ("op", "dot", '<tspan class="cn">逐元素乘</tspan>'),
            ("op", "plus", '<tspan class="cn">残差相加</tspan>'),
            ("op", "C", '<tspan class="cn">四路拼接</tspan>'),
            ("arrow", "blue", "", '<tspan class="cn">前向特征主链</tspan>'),
            ("arrow", "sage", "", '<tspan class="cn">门控残差支路</tspan>'),
            ("arrow", "lav", "5 3", '<tspan class="cn">仅训练期</tspan>'),
        ],
    )

    return c.build()


if __name__ == "__main__":
    out = Path(__file__).with_suffix(".svg")
    out.write_text(build_demo(), encoding="utf-8")
    print("Wrote", out)
