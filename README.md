# academic-svg-diagram — 学术论文高精度 SVG 架构图技能包

一套面向学术论文、硕博学位论文与系统方案的高颜值 **SVG 矢量绘图 Skill**。内含无边框三面 3D 张量体、展开式神经网络/图注意力/跨候选注意力/残差投影/决策树/特征芯片、**渐变竖排卷积与 MLP 层叠（`layer_stack`）、按真实维度比例绘制的竖条拼接（`concat_bar`）、斜纹零填充向量与矩阵（`padded_vector_strip` / `padded_matrix_grid`）、连续策略分布曲线（`distribution_curve_glyph`）、左竖色条分组框（`zone_box(header_style="accent_bar")`）、底部通栏图例（`legend_bar`）、数据库圆柱体/闭环/监控图标（`db_cylinder_icon` / `cycle_loop_icon` / `monitor_icon`）**，以及跨分支渐变融合（`gradient_box`）、局部放大光束（`zoom_callout`）、虚化跳过层（`layer_box(inactive=True)`）与分区徽章（`section_tab`）等顶会级矢量图元。

配套 9 套学术顶刊配色（`nordic`、`morandi_loop`、`ms3match`、`nature_npg`、`okabe_ito`、`tol_bright`、`grounding_dino`、`blip_pastel`、`decision_tf`）、`librsvg` 安全的显式 `dy` 上下标与矢量 `⊙` 符号、Iconify/yesicon 开源图标接入、宋体 + Times New Roman 混排规范、**A4 打印字号自动审计**，以及自动导出矢量 PDF 与 300 DPI PNG 的命令行工具。

## 目录结构

```text
academic-svg-diagram/
├── SKILL.md                      # Agent 核心规范与执行流程
├── README.md                     # 安装与使用说明（本文件）
├── scripts/
│   ├── svg_primitives.py         # 可直接导入的纯 Python 矢量图元库（零第三方依赖）
│   └── render_svg.py             # SVG → 矢量 PDF + 300 DPI PNG + A4 打印字号审计
├── references/
│   ├── design_system.md          # 9 套顶刊配色表、A4 打印字号换算、配套数据图规范与 14 条自检清单
│   └── layout_archetypes.md      # 8 类学术图与系统架构图版式骨架
└── examples/
    ├── demo_arch.py              # 双支路训练/执行架构图最小示例
    └── demo_multibranch.py       # 三栏多分支异构编码 + 门控融合 + 双头架构示例
```

## 快速安装到不同 AI Coding 工具

可以直接 `git clone` 到对应工具的全局或项目级 skills 目录，后续通过 `git pull` 一键同步更新：

```bash
# Codex（全局）
git clone https://github.com/oldtommmy/academic-svg-diagram.git ~/.codex/skills/academic-svg-diagram

# Claude Code（全局）
git clone https://github.com/oldtommmy/academic-svg-diagram.git ~/.claude/skills/academic-svg-diagram

# Antigravity（全局 / 项目级）
git clone https://github.com/oldtommmy/academic-svg-diagram.git ~/.gemini/antigravity/skills/academic-svg-diagram
# 或放入 <项目根目录>/.agents/skills/academic-svg-diagram/
```

- **Cursor**：在 `.cursor/rules/` 引用其中的 `SKILL.md` 与 `references/design_system.md`。

## 环境依赖（macOS 示例）

- Python 3.8+（图元库 `svg_primitives.py` **零第三方依赖**）
- 导出工具 `render_svg.py` 会按顺序自动检测本机已安装工具：`rsvg-convert`、`inkscape` 或 `cairosvg`（推荐 `brew install librsvg`，矢量 PDF 与高清 PNG 导出极快且字体准确）。
- 导出后的 `.svg` 可直接拖入 **Microsoft PowerPoint → 右键“转换为形状”** 进行纯原生矢量微调。

## 本地快速试跑

```bash
python3 examples/demo_arch.py
python3 scripts/render_svg.py examples/demo_arch.svg --outdir /tmp/svg_demo --dpi 300 --strict-print-audit

python3 examples/demo_multibranch.py
python3 scripts/render_svg.py examples/demo_multibranch.svg --outdir /tmp/svg_demo --dpi 300 --strict-print-audit
```
