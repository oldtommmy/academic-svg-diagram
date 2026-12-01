---
name: academic-svg-diagram
description: >-
  Designs and renders publication-grade, pure-white academic SVG diagrams
  (architecture overviews, neural mechanism schematics, ReAct/agent closed-loop
  flows, and side-by-side comparisons) with borderless 3D tensor volumes,
  unfolded network/graph/matrix primitives, harmonious Nordic/Morandi palettes,
  SimSun + Times New Roman typography, and automated cropped PDF + 300 DPI PNG
  export. Use when the user asks to draw, redesign, polish, or convert an
  academic paper or thesis architecture/mechanism figure into clean vector SVG/PDF/PNG.
---

# Academic SVG Diagram Skill

Create clean, spacious, publication-ready academic SVG diagrams inspired by top-tier computer vision / robotics / AI Master's theses (`SimSun` + `Times New Roman`, borderless 3-face 3D volumes, unfolded vector components, zero "box prison" clutter).

## Core Visual Principles (Non-Negotiable)

1. **Pure White Canvas & Zero Tinted Zone Backdrops**: Outer background `#FFFFFF` with `>= 20px` margin on all four sides. Functional dashed grouping boxes MUST use `fill="none"` (pure white inside) and only enclose genuinely distinct runtime/training branches—never wrap inputs, losses, or legends in prison boxes.
2. **Borderless 3-Face 3D Volumes**: Render tensors, recurrent blocks, and feature slabs as soft 3-face 3D volumes (`top` light, `front` medium, `side` shaded) with **NO dark outlines**. Use thin dark borders ONLY on small lightweight white operator pills (`Norm`, `Mask`).
3. **Unfold Modules Instead of Labeling Boxes (Anti-"Box Prison" Rule)**: NEVER draw an architecture or pipeline diagram as 6–8 identical rounded rectangles filled only with text. Replace generic text boxes with visual semantics:
   - MLP / Encoder → unfolded node-edge network glyph (`mlp_glyph`);
   - Graph Attention → weighted edges converging to focal `α` hub (`graph_attn_glyph`);
   - Multi-Head / Cross-Candidate Self-Attention → unfolded attention weight grid (`attention_matrix_glyph`);
   - Decision Tree Search / Pruning → root-to-leaves pruned tree (`decision_tree_glyph`);
   - Step + Linear Penalty Objective → mini axes & step curve (`step_penalty_glyph`);
   - Narrow-Aisle Scheduling Scene → shelf corridor + lock gate + opposing AGVs (`aisle_scene_glyph`);
   - Top-$K$ / Routing → mini ego star + score bar spectrum with threshold line (`sparse_router_glyph`);
   - Concatenated Features → multi-color stacked 3D slabs (`slab_stack`), proportional segmented vector strip (`feature_strip`), OR slender dimension-proportional vertical concatenation bar (`concat_bar`) for heterogeneous multi-branch fusion;
   - Deep Sequential Conv / MLP Stacks → tapered vertical rotated-text slabs with progressive shading (`layer_stack` / `vertical_layer_slab`);
   - Multi-Branch Inputs & Padded Tensors → `padded_vector_strip` (with `#diagHatch` zero-padded tail), `padded_matrix_grid` (active pastel rows + hatched padded rows), and `token_cells` separated by whisper-light `lane_divider` lines inside `zone_box(..., header_style="accent_bar")`;
   - Continuous Policy & Training-Only Heads → `distribution_curve_glyph` inside solid tinted deployable `head_card` vs. pure-white dashed training-only `head_card(..., dashed=True)`;
   - Sparse/Padded Matrix → `2D` grid enclosed in mathematical square brackets `[ ... ]` with `0` in hatched empty cells (`matrix_grid`);
   - Cross-Branch Fusion → smooth two-hue gradient block (`gradient_box`, Grounding DINO style);
   - Zoomed Sub-Module Callout → translucent spotlight trapezoid (`zoom_callout`) linking overview to expanded detail panel behind foreground shapes, with `section_tab` badges and clean `divider_line` partitions;
   - Bypassed / Masked / Shared Layers → uniform `layer_box` bars where same color = shared weights across branches, and `inactive=True` renders a hatched muted bypassed layer (BLIP style);
   - Discrete Values / Actions → bar spectrum (`bar_spectrum`) + pill output;
   - Domain Actors & System Semantic Icons → use built-in/external icons strictly for genuine physical actors, storage cylinders, UI screens, closed loops, or top-level verification shields (`agv_icon`, `drone_icon`, `shield_icon`, `db_cylinder_icon`, `monitor_icon`, `cycle_loop_icon`) — NEVER attach decorative emoji/traffic-sign clipart (stop signs, anchors, clocks, rulers) to standard numerical features, regularization terms, or early-stopping clauses.
4. **Crisp Single-Outline Operators & Restraint on Lines/Dots**:
   - Draw `C` (Concat), `+` (Add), `×`, and `⊙` (Mask/Dot product) inside ONE clean thin stroke circle (`op_circle`). Never put Unicode `©` or `⊕` inside a second circle.
   - Render `∑` as a standalone lightweight math symbol without an enclosing circle (`math_sum`).
   - Keep normal dataflow and constraint arrows **solid**; reserve **dashed** arrows strictly for secondary skip/prior/cross-batch feedback paths so line style stays meaningful.
5. **Clean Orthogonal Buses (Zero Unnecessary Dots)**: When multiple outputs converge to the same target (e.g., group returns $J_1..J_G$ or losses), merge them onto ONE vertical/horizontal bus with `merge_bus(..., show_dots=False)` and a single terminal arrowhead—avoid circuit-board dots on routine merges.
6. **Natural Reading Flow & Balanced Density**:
   - Prefer **Top-Left → Middle → Bottom-Right** (Z-flow) or **Left → Right** reading order with balanced left/right visual mass. Do **NOT** start inputs in the bottom-left corner, snake upward, and U-turn backward across the top, which leaves the top-left quadrant empty and overloads the right side.
7. **Typography & Label Discipline**:
   - Chinese: `SimSun` (`宋体`, fallback `Songti SC`); English/Math: `Times New Roman` (variables italic `<tspan class="it">`, operators upright). For cross-renderer PDF fidelity (`rsvg-convert` / Inkscape / PowerPoint), prefer explicit `dy` sub/superscripts via `SvgCanvas.rich_math(...)` over CSS `baseline-shift`, and use `inline_odot()` instead of Unicode `⊙` in inline formulas.
   - Remove redundant parenthetical explanations inside the diagram; state each label directly and cleanly.
   - Bottom legend uses either a compact bottom-right mini-primitive legend or a full-width hairline-separated `legend_bar()` (combining operator glyphs and arrow styles)—do **NOT** add a `"图例说明"` heading.

## Workflow

### Step 1: Select Palette & Layout Archetype
Read [design_system.md](./references/design_system.md) and [layout_archetypes.md](./references/layout_archetypes.md) to pick:
- **Palette**: `nordic` (default MARL/GNN), `morandi_loop` (ReAct/LLM closed loops), `ms3match` (6-color CV), `nature_npg` (*Nature* NPG tones), `okabe_ito` (*Nature Methods* colorblind-safe), `tol_bright` (IEEE/Science print-safe), `grounding_dino` (ECCV 2024 cross-modal blue/sage/gold + purple tabs), `blip_pastel` (ICML 2022 soft weight-sharing pastels), or `decision_tf` (NeurIPS 2021 crisp RL/sequence token colors).
- **Archetype & Anti-Monotony Rule**: Pick from 8 archetypes in [layout_archetypes.md](./references/layout_archetypes.md): Dual-Branch Train/Execute, Closed-Loop Cycle, Side-by-Side Comparison, Multi-Stage Pyramid, Multi-Tier 2D Architecture + Worked-Example Walkthrough, Overview + Zoomed Sub-Module Panels, **3-Column Multi-Branch Heterogeneous Encoder → Gated Fusion → Dual Head**, or **Layered Software / Cyber-Physical System Architecture**. Never draw consecutive figures using the same 1D single-row horizontal strip.
- If generating companion quantitative figures (Matplotlib bar/scatter/line plots), follow **Section 3.6 of [design_system.md](./references/design_system.md)** for print `figsize` and semantic bar-chart highlighting.

### Step 2: Author Diagram Using `scripts/svg_primitives.py`
Import helpers from [svg_primitives.py](./scripts/svg_primitives.py) (see [demo_arch.py](./examples/demo_arch.py) for a working template):
- **A4 Print-Size Scaling Law (Critical)**: Compute actual printed size on A4 thesis paper (`\linewidth ≈ 439 pt`, typical `0.98\linewidth ≈ 430 pt`) via:
  `printed_pt = effective_svg_px × (printed_width_pt / viewBox_width)`.
  Recommend `viewBox` width **`900–960 px`** inserted at `0.98–1.0\linewidth` (`0.45–0.49 pt/px`). Enforce **effective SVG font `>= 15.5–16 px`** (`>= 7.0 pt` minimum printed!), body labels `17–18 px`, module titles `18.5–20 px`, zone/section headers `20–22 px`. Call `canvas.min_font_px()` to verify.
- **Ban `<g transform="scale(s)">` Shrinkage (`s < 0.85`) on Text-Bearing Modules**: Never cram 3+ mini pipelines side by side by shrinking a module below `0.85` (which crushes internal text like `Linear/ReLU/LN` down to `< 4 pt` in print). Represent repetition cleanly with **2 concrete rows (`c₀`, `c₁`) + `⋮`** at `scale=1.0`.
- Verify no node/arrow sits within `20px` of the viewBox edge.

### Step 3: Render Cropped Vector PDF, 300 DPI PNG & Print Audit
Run [render_svg.py](./scripts/render_svg.py):
```bash
python3 scripts/render_svg.py path/to/diagram.svg --outdir path/to/out --dpi 300 --strict-print-audit
```
This produces `<name>.pdf` (cropped vector with embedded font subsets when supported), `<name>.png` (300 DPI raster preview), and runs an **automated A4 Print-Font Legibility Audit** (`--min-print-pt 7.0`, `--print-width-pt 430.0`, accounting for cumulative `<g transform="scale(...)">` and `matrix(...)`) so sub-7pt labels fail fast before reaching the manuscript.

### Step 4: Mandatory Visual Self-Check (`read_file`)
**Always visually inspect the generated `.png` with `read_file` and confirm zero audit warnings before finishing.** Check every item:
- Print-font audit reports `PASS` (no text prints `< 7.0 pt`, no text block shrunk via `scale < 0.85`);
- Natural Top-Left → Bottom-Right / Left → Right flow with balanced left/right visual density and zero backward U-turns;
- Zero clipped text or cut-off arrowheads on all four edges;
- Zero text overlapping icons, boxes, dashed zone lines, or arrows;
- Zero circle-in-circle operators (`©`/`⊕` inside another circle);
- Pure white background (no unwanted gray/beige fill inside dashed group zones).

Fix any defect in the Python SVG generator and re-render until spotless. Users can also drag any generated `.svg` directly into Microsoft PowerPoint ("Convert to Shape") for manual fine-tuning.
