# Design System & Visual Quality Rubric

## 1. Typography

- **Chinese text**: `SimSun` (`宋体`, fallback `Songti SC`) — light, crisp, and matches Chinese thesis body text seamlessly. Avoid heavy `SimHei` on dense architecture diagrams.
- **English & Math (`librsvg`-Safe Subscripts & Inline Operators)**: `Times New Roman` — italicize mathematical variables (`p`, `Q`, `R`, `z`, `Δ`, `θ`) via `<tspan class="it">`, keep operators/acronyms upright (`GRU`, `MLP`, `Top-K`, `LLM`, `JSON`). Prefer explicit `dy` shifts via `SvgCanvas.rich_math("f_{lidar} ∈ R^{128}")` over CSS `baseline-shift: sub/super` (which varies across `librsvg`/Inkscape/PPT), and use `inline_odot()` for crisp vector `⊙` instead of Unicode `⊙` (which often falls back to a mismatched sans/emoji glyph in PDF).
- **A4 Print-Size Scaling Law & Minimum SVG Font Sizes** (`printed_pt = effective_svg_px × (printed_width_pt / viewBox_width)`, where A4 thesis `\linewidth ≈ 439 pt`, `0.98\linewidth ≈ 430 pt`, readable floor **`>= 7.0–7.5 pt`**):

| `viewBox` Width | Scale at `0.98\linewidth` (`430 pt`) | Min Legible SVG Text (`>= 7.0 pt`) | Body / Formula Labels (`8–8.5 pt`) | Zone & Card Headers (`8.5–9.5 pt`) |
|---|---|---|---|---|
| `900–960 px` *(Recommended)* | `0.45–0.48 pt/px` | **`>= 15.5–16 px`** | `17–18 px` | `18.5–21 px` |
| `1000 px` | `0.43 pt/px` | **`>= 16.5 px`** | `18–19.5 px` | `20–22 px` |
| `1200–1260 px` | `0.34–0.36 pt/px` | **`>= 20–21 px`** | `22–24 px` | `24–26 px` |

- **Never use `<g transform="scale(s)">` with `s < 0.85` on text-bearing primitives** (`residual_block_glyph`, `encoder_card`, `chip_row`): shrinking a complex block to fit 3 copies in a narrow column collapses internal labels below `4–5 pt` in print. Keep `scale=1.0` and show 2 representative candidates (`c₀`, `c₁`) plus `⋮`.

## 2. Curated Palettes (`svg_primitives.PALETTES`)

### `nordic` (Default for MARL / GNN / RL / Robotics)
| Semantic Role | Top | Front | Side | Accent |
|---|---|---|---|---|
| Mist Slate-Blue (Observations / GRU / Baseline) | `#DCE8F4` | `#B3CCE6` | `#8BAED4` | `#4A729B` |
| Soft Sage-Teal (Regions / Attention / Aux Loss) | `#DCEFE6` | `#B4DBC9` | `#8CC0AA` | `#417E66` |
| Warm Sand-Apricot (Sparse Routing / Highlight) | `#FCEAD9` | `#F3CCB0` | `#E3AC84` | `#B86B35` |
| Soft Lavender-Mist (Joint Action / Value Head) | `#EAE6F5` | `#CEC5E6` | `#AEA1D4` | `#665897` |

### `morandi_loop` (ReAct / LLM Agents / Event-Driven Control)
- **Mist Steel Blue** (`#F1F6FA` / `#7A9BB8` / `#4E7496`): Prompts, Plans, Execution pipelines.
- **Warm Caramel** (`#FDF5EC` / `#E5BD92` / `#A65C2B`): Frozen LLM, Center loop title, Action highlights.
- **Sage Green** (`#EFF7F3` / `#A9CEBA` / `#3B7257`): Verification, Certificates, Normal closed-loop return.
- **Muted Coral** (`#FBF1F1` / `#DEACAC` / `#964444`): Abnormal observation, Error/Abort branch.

### `ms3match` (Multi-Scale CV / Feature Pyramids)
- Adds **Soft Butter Yellow** (`#FFF2CC` / `#FFE699` / `#BF9000`) for correlation/matching volumes alongside Sky Blue, Mint Green, Peach Coral, Lavender, and Silver Grey.

### `nature_npg` (*Nature* Publishing Group Style)
- High-clarity academic tones: NPG Navy (`#3C5488`), NPG Teal (`#00A087`), NPG Cyan (`#4DBBD5`), NPG Coral-Red (`#E64B35`), NPG Peach (`#D97B59`), Slate-Lavender (`#6C789A`).

### `okabe_ito` (*Nature Methods* Colorblind-Safe Gold Standard)
- Distinguishable under all forms of color-vision deficiency: Deep Blue (`#0072B2`), Bluish Green (`#009E73`), Amber Orange (`#E69F00`), Vermillion (`#D55E00`), Sky Blue (`#56B4E9`), Reddish Purple (`#CC79A7`).

### `tol_bright` (IEEE / Science Print-Safe Palette)
- Crisp primary contrast safe for grayscale proceedings: Cobalt (`#4477AA`), Forest (`#228833`), Coral-Rose (`#EE6677`), Cyan (`#66CCEE`), Olive-Gold (`#CCBB44`), Plum (`#AA3377`).

### `grounding_dino` (ECCV 2024 Cross-Modal Overview + Zoom Palette)
- **Visual / Spatial Branch (`blue`)**: Sky Blue (`#E4EEF8` / `#B7D3ED` / `#79AEDC` / `#4A82B5`) for main perception/spatial streams.
- **Text / Rule Branch (`sage`)**: Yellow-Green Sage (`#F3F6E8` / `#E0E6C3` / `#CFDCD1` / `#6D8458`) for auxiliary/symbolic inputs and encoders.
- **Cross-Branch Fusion**: `gradient_box(..., fam_left="sage", fam_right="blue")` blending `#E0E6C3 → #B7D3ED`.
- **Decoder / Spotlight Highlight (`apricot`)**: Soft Gold (`#FFDC74`) for cross-attention decoder and `zoom_callout()` spotlight cones.
- **Section Badges & Dividers (`lav`)**: Deep Academic Purple (`#7030A0` / `#9D77AA`) for `section_tab()` badges and `divider_line()`.

### `blip_pastel` (ICML 2022 Weight-Sharing Pastel Palette)
- Designed so **identical color strictly encodes shared weights** across branches alongside charcoal ink (`#404D52`):
  - **Shared FFN / Projection (`blue`)**: Ice Cyan (`#C2E9F8`), **Cross-Attention (`apricot`)**: Warm Apricot (`#FCE0B9`), **Bi-Directional / Online (`coral`)**: Soft Peach (`#FCDDC7`), **Causal / Variant (`sage`)**: Mint Sage (`#E2F0D9`), **Training Objectives (`yellow`)**: Butter Yellow (`#FFE699`), **Slate Backbone (`lav`)**: Cool Mist (`#DEEAF6` / `#5A6C73`).

### `decision_tf` (NeurIPS 2021 Sequence / RL Role-Encoded Palette)
- High-legibility semantic token distinction over cool slate transformer trunk (`#E2EAF0` / `#93A8C1` / `#566E8B`):
  - **Return / Objective Token (`blue`)**: Cerulean (`#85BCDA` / `#0173B2`), **State / Context Token (`sage`)**: Mint Teal (`#84D0BB` / `#019E73`), **Action Token (`apricot`)**: Warm Ochre (`#EFCA8B` / `#DE8F06`), **Prediction / Output Head (`coral`)**: Burnt Orange (`#E8B287` / `#D05F07`).

## 3. Replace "Box-with-Text" With Unfolded Primitives

| Abstract Concept | Unfolded Primitive (`svg_primitives.py`) |
|---|---|
| Neural Encoder / MLP / Projection | `mlp_glyph()` (node-edge network, unboxed) |
| Graph Attention / Aggregation | `graph_attn_glyph()` (weighted edges -> hub) |
| Self-Attention / Cross-Candidate Attention | `attention_matrix_glyph()` (unfolded weight grid) |
| Decision Tree Search / Pruning | `decision_tree_glyph()` (root -> pruned `×` & feasible optimum) |
| Step + Linear Tail Penalty Function | `step_penalty_glyph()` (axes + step jump curve at `1.1×`) |
| Narrow-Aisle Mutual-Exclusion Scene | `aisle_scene_glyph()` (shelf corridor + gate lock + opposing AGVs) |
| Top-$K$ Routing / Selector | Ego star + `bar_spectrum(..., threshold_y=...)` |
| Multi-Group Numerical Vector | `feature_strip()` (proportional `[ seg | seg ]` bar, NO clipart pile) |
| Concatenated Vector `[o, g, e]` | `slab_stack()` (3D slices) or `concat_bar()` (proportional vertical dimension bar) |
| Deep Conv / Linear Layer Stack | `layer_stack()` / `vertical_layer_slab()` (tapered rotated-text slabs with progressive shading) |
| Padded / Multi-Group Tensor Inputs | `padded_vector_strip()` / `padded_matrix_grid()` (diagonal `#diagHatch` tail) / `token_cells()` |
| Continuous Stochastic Policy Head | `distribution_curve_glyph()` (dual translucent PDF curves) inside `head_card()` |
| Deployable vs. Training-Only Head | `head_card(..., dashed=False)` (soft tinted) vs `head_card(..., dashed=True)` (pure white dashed) |
| Multi-Branch Zone Header & Lanes | `zone_box(..., header_style="accent_bar")` + faint `lane_divider()` (zero nested boxes) |
| Full-Width Legend Strip | `legend_bar()` (hairline rule + unified operators & arrow semantics) |
| Sparse/Padded Tensor `R^t` | `matrix_grid()` (bracketed `[ ]` + hatched `0` cells) |
| Cross-Branch Fusion Module | `gradient_box()` (left-to-right two-hue blend) |
| Overview-to-Detail Zoom Link | `zoom_callout()` (translucent spotlight trapezoid behind foreground) |
| Panel Partition & Numbered Header | `section_tab()` (`#7030A0` pill) + `divider_line()` |
| Shared vs. Bypassed Sub-Layer | `layer_box()` (`inactive=True` renders hatched ghosted layer) |
| Q-Values / Action Logits | `bar_spectrum()` with highest bar highlighted |
| Summation Across Agents | `math_sum()` (standalone `∑`, NO circle) |
| Concat / Add / Mask-Multiply | `op_circle(..., kind="C" \| "plus" \| "dot")` (single circle) + `inline_odot()` in formulas |
| Domain & System Vector Icons | `agv_icon()`, `drone_icon()`, `chip_icon()`, `shield_icon()`, `db_cylinder_icon()`, `monitor_icon()`, `cycle_loop_icon()` |
| External Open-Source SVG Icon | `fetch_iconify_svg()` + `embed_svg_icon()` |

### Top-Conference Visual Idioms (Grounding DINO / BLIP / Decision Transformer / Multi-Branch RL)
1. **Cross-Branch Gradient + Spotlight Zoom (Grounding DINO, ECCV 2024)**: Instead of crowding all sub-layer details inside one busy overview diagram, draw a concise overall architecture on the left and expand 1–2 dense modules on the right behind clean `divider_line()` + `section_tab()` headers, connected via translucent `zoom_callout()` cones. Use `gradient_box()` whenever two streams fuse.
2. **Color = Shared Parameters + Ghosted Bypassed Layer (BLIP, ICML 2022)**: In multi-branch or multi-stage figures (`blip_pastel`), strictly assign identical fill colors ONLY to shared-weight modules, and use `layer_box(..., inactive=True)` (hatched + dashed muted border) to mark bypassed/masked/disabled components without breaking structural symmetry.
3. **Role-Colored Token Strip + Concrete Anchor Icons (Decision Transformer, NeurIPS 2021)**: Keep transformer/attention trunks neutral slate (`lav`/`grey`), give each semantic token type its own role hue (`decision_tf`: state = teal, action = ochre, return/goal = blue, head = burnt orange), and anchor concrete example inputs (`21`, mini state grid, action cross) directly underneath.
4. **3-Column Multi-Branch Heterogeneous Encoding & Gated Fusion**: Use equal-height dashed columns with `header_style="accent_bar"` (`4×17 px` vertical pill + left-aligned title), separate parallel input branches with whisper-light `lane_divider()` lines instead of nested boxes, pack sequential Conv/MLP blocks as tapered `layer_stack()` vertical slabs, visualize heterogeneous concatenation with a strictly dimension-proportional `concat_bar()`, distinguish online vs training-only heads via solid vs white-dashed `head_card()`, and anchor a clean full-width `legend_bar()` along the bottom.
5. **Semantic Vector Icons in Software/System Architectures**: In layered system architectures, never render storage, UI, or control loops as plain text strips—pair bordered pastel cards with standard icons (`db_cylinder_icon()` for databases/archives, `monitor_icon()` for UI/visualization, `shield_icon()` for preflight/safety gates, `cycle_loop_icon()` for real-time closed loops) and explain arrow semantics in a bottom `legend_bar()`.

## 3.5 External Vector Icons (Agent-Friendly Workflow)

1. **Primary Agent Source — Iconify Public REST API (`https://api.iconify.design/{prefix}/{name}.svg`)**: Zero API key, zero login; directly returns clean single-color SVGs from 200+ libraries (`lucide`, `tabler`, `heroicons`, `carbon`, `mdi`). Search via `https://api.iconify.design/search?query=...&limit=10`, fetch via `fetch_iconify_svg("lucide:truck")`, and embed via `canvas.embed_svg_icon(...)`.
2. **Human Visual Browser — `yesicon.app`**: Powered by the same Iconify icon index. Pick an ID visually on `yesicon.app`, then pass `prefix:name` straight to `fetch_iconify_svg()`.
3. **`iconfont.cn`**: Great for specialized Chinese UI/industrial vectors (requires account login/manual SVG download). Download the `.svg` locally and pass its text to `canvas.embed_svg_icon()`.
4. **Offline-First Rule**: Whenever running in a restricted/offline sandbox, prefer built-in primitives (`agv_icon`, `aisle_scene_glyph`, `attention_matrix_glyph`, `decision_tree_glyph`, `step_penalty_glyph`, `mlp_glyph`, `slab_stack`, `bar_spectrum`) or inline SVG icon snippets.

### Restraint Rules: Anti-Icon-Spam & Dashed-Line Discipline
1. **No Decorative Clipart on Math/Features**: Never pile small icons (clocks, rulers, Venn circles) onto numerical feature groups (use `feature_strip()`), and never put traffic stop signs, ship anchors, or flame icons on loss terms (`KL <= 0.03`, `0.02 * D_KL`)—crisp math labels read cleaner and look genuinely academic.
2. **Solid vs. Dashed Arrows**: Default to **solid** arrows for all dataflow and in-step constraints; use **dashed** lines sparingly (only residual skips, fixed rule priors, or cross-batch parameter copy-back).
3. **Zero Unnecessary Bus Dots**: `merge_bus()` defaults to `show_dots=False` (clean orthogonal join without solder dots).

## 3.6 Companion Data-Plot Rules (Matplotlib / Quantitative Subfigures)

When authoring Python (`matplotlib`) data charts alongside mechanism diagrams, apply the same A4 print discipline:
1. **Physical `figsize` Matches Printed Width**: Avoid huge canvases (`9.2–10.7 in`) that get shrunk by `0.54–0.63×` inside `0.95\linewidth`. Set **`figsize=(7.0–7.2, H)`** for 2-panel figures and **`figsize=(8.2–8.4, H)`** for 3-panel figures, inserted in LaTeX at `0.98–1.0\linewidth`.
2. **Minimum Matplotlib Fonts**: Use `rcParams["font.size"] >= 11.5–12`, subplot titles `12.5–13`, and bar-top digits / legends / in-plot annotations **`>= 9.5–10.5`** so every printed digit stays **`>= 7.0 pt`** on A4 paper.
3. **Strict 3-Hue Semantic Cap on Ablation Bar Charts (Anti-Rainbow Rule)**: Never paint 5 bars in 5 different rainbow colors (looks messy and defeats hierarchy). Cap ablation bar charts at **at most 3 hues**: highlight our **full/proposed model** in primary accent (NPG Coral-Red `#E64B35`, matching its diamond/line highlight in companion scatter/curve panels), mute the **worst structural baseline** in neutral slate-grey (`#8491B4`), and keep **all intermediate single-factor ablations in ONE uniform primary color** (NPG Navy `#3C5488`).
4. **Pareto Scatter Honesty, Sample Denominators & Legend Placement**:
   - Never leave an **unlabeled grey dot sitting directly on a Pareto-frontier corner** right underneath the highlighted main model (explicitly label any Pareto-corner point—e.g., `带价值网络对照` or overlapping baseline—so reviewers cannot mistake it for an omitted stronger external baseline);
   - Whenever single-run rules (`n=8`) and multi-seed models (`n=56`) share a percentage axis, state the sample sizes explicitly in the subtitle/footer/callout (e.g., `规则 n=8，学习方法 n=56`);
   - Keep a right-panel-only legend inside or directly beneath that panel rather than centered across the entire figure below an unrelated left panel.

## 4. 14-Point Visual & Print Self-Check (Run After Rendering PNG)

1. Canvas is pure white (`#FFFFFF`); dashed group boxes have `fill="none"`.
2. Every edge has `>= 20px` clear margin; no clipped letters or arrowheads.
3. Zero text overlaps with icons, arrows, or dashed lines.
4. No "circle-in-circle" operators (`©`/`⊕` double borders).
5. `∑` has no enclosing circle unless explicitly desired as a node.
6. Multi-source inputs to a single target merge into ONE orthogonal bus (`merge_bus`).
7. 3D cubes and slabs are borderless (shaded purely by 3 face values).
8. Parenthetical explanations inside labels are removed.
9. Bottom-right legend uses mini primitives without a `"图例说明"` heading.
10. Variables are italic; Chinese uses `SimSun`; English/Math uses `Times New Roman`.
11. At most 4–5 harmonious hues appear on one figure (bar charts use semantic highlighting instead of flat monochrome).
12. Arrow directions match the exact training vs execution dataflow in prose.
13. **A4 Print-Font Audit Passes (`>= 7.0 pt`)**: `render_svg.py --strict-print-audit` passes with zero violations and no `scale < 0.85` shrinkage on text-bearing blocks.
14. **Natural Flow & Left-Right Balance**: Layout progresses cleanly Top-Left → Bottom-Right or Left → Right with balanced density and zero backward U-turns.
