# 8 Layout Archetypes for Academic SVG Diagrams

## 1. Dual-Branch Training & Decentralized Execution (`nordic`)
- **Left Column (Unboxed)**: Environment / input arena (`url(#grid)` card + domain icons) flowing down into clustering/preprocessing and multi-slice tensor output.
- **Center Top Dashed Zone (`fill="none"`, warm apricot stroke)**: Online / Decentralized Execution branch (`训练与分散执行`), strictly horizontal left-to-right flow ending at action output pill.
- **Center Bottom Dashed Zone (`fill="none"`, slate-blue stroke)**: Training-Only Critic / Auxiliary branch (`仅训练`), aligned horizontally below the upper branch.
- **Right Top (Unboxed)**: Outputs merge via ONE vertical `merge_bus()` into soft-tinted loss cards and a total loss pill, with ONE clean dashed green feedback line returning along the top margin of the upper zone.
- **Right Bottom (Unboxed)**: Subtle thin horizontal divider + compact 2-column visual legend (no `"图例说明"` heading).

## 2. Event-Driven Closed-Loop / ReAct Architecture (`morandi_loop`)
- **Center Anchor**: Clean open whitespace containing the loop title (`ReAct 事件驱动闭环`), 3-word cycle (`Reason → Act → Observe`), and trigger condition. Optionally surround with faint low-opacity (`0.25`) curved phase arcs.
- **Clockwise Ring (① → ② → ③ → ④ → ⑤ → ⑥)**:
  - Top-center (`①` Request / Prompt), Left-mid (`LLM` with chip + snowflake icon), Bottom-left (`②` Plan JSON), Bottom-center (`③` Verifier/Planner with shield + layers icon), Bottom-right (`④` Certificate JSON), Right-mid (`⑤` Safe Execution), Top-right (`⑥` Observe Feedback).
- **Guardrails**: Leave generous margins on the left (for abort branches) and bottom (for nominal fast-loop return lines) so text never clips at the canvas edge.

## 3. Side-by-Side Mechanism Comparison `(a)` vs `(b)` (`nordic` or `ms3match`)
- Two equal-width pure-white dashed frames side by side (`gap >= 28px`), identical scale and input placement on both sides.
- `(a)` shows baseline/dense mechanism with muted/dashed noise links; `(b)` highlights the proposed mechanism using warm-apricot flow, binary hatched mask matrix, and subtle dashed gradient arc (`STE` / feedback).

## 4. Multi-Stage Feature Pyramid / CV Pipeline (`ms3match`)
- Leftmost real/schematic sample thumbnail → Backbone encoder with multi-color vertical feature slabs → Cross-feature 3D fusion cubes + `op_circle("dot")` weighting → Coarse-to-fine decoder slabs → Rightmost prediction map + MS3Match-style visual legend at bottom right.

## 5. Multi-Tier Hybrid Architecture + Worked-Example Walkthrough (`nature_npg` / `nordic`)
Use this archetype to avoid drawing consecutive figures as identical 1D horizontal icon strips:
- **Avoid 1D Strip Monotony**: Never place two adjacent thesis figures (e.g., architecture + training pipeline) as single-row horizontal flows of generic icons inside one dashed box.
- **Default: Balanced Top-Left → Middle → Bottom-Right 3-Tier Flow**: Start domain inputs and rule gating in the **top-left**, flow right into concrete `chip_row` features & shared encoding (**top-right**), expand full-width across the **middle tier** (`residual_block_glyph` + `attention_matrix_glyph` + skip residual) with balanced left/right visual density, and finish cleanly from **bottom-left** scoring to **bottom-right** deterministic verification/execution—never starting bottom-left only to snake upward and U-turn backward. Route side priors (e.g., fixed rule anchor paths) along a clean vertical edge bus with zero arrow crossings.
- **When Bottom-Up Is Appropriate**: Reserve bottom-to-top stacking (`bottom` inputs → `middle` `encoder_card` + `residual_block_glyph` → `top` losses) ONLY for symmetric full-width stacked dual-tower / training pipelines where inputs span the entire bottom row, group rollouts (`dim_bracket` spanning $g=1..G$) or target/reference comparisons (`flame_badge` vs `ice_badge`) sit in parallel middle columns, and objectives span the top row.
- **Worked-Example Concrete Anchoring**: Replace abstract labels like `"21-dim features"` or `"token embedding"` with named visual slices (e.g., `[Stage 8d] [Wait 3d] [Grant 4d] [Couple 2d] [Pos 4d]`) or 2 representative candidates (`c₀ vs c₁` + `⋮`) at full `scale=1.0`.

## 6. Overview + Zoomed Sub-Module Detail Panels (`grounding_dino` / `nordic`)
Use this archetype when a single diagram must show **both** macro pipeline context and internal block mechanics (avoiding either cluttered overstuffed boxes or empty abstract labels):
- **2-Column Clean Partition**: Use `section_tab()` badges (`1. Overall`, `2. Module A`, `3. Module B`) and crisp `divider_line()` separators (NO heavy nested dashed prison boxes). Left column (~45–48% width) shows the compact end-to-end overview; right column (~52–55% width) stacks 1–2 zoomed sub-module panels cleanly.
- **Spotlight Zoom Callouts**: Call `zoom_callout(src_rect, dst_rect, fam="apricot" | "sage")` to project a fading translucent trapezoid from each compact overview block in Column 1 to its expanded inner layout in Column 2. Because `zoom_callout()` pushes to `bg_elements`, foreground modules and arrows stay crisp on top.
- **Cross-Branch Fusion & Ghosted Comparisons**: Render two-stream fusion modules with `gradient_box(..., fam_left=..., fam_right=...)`, and use `layer_box(..., inactive=True)` when illustrating disabled/masked sub-layers inside aligned structural stacks.

## 7. 3-Column Multi-Branch Heterogeneous Encoder → Gated Fusion → Dual Head (`nordic`)
Best for multi-modal / heterogeneous-input policy networks (LiDAR/vision + task context + dynamic obstacles + ego state) where dimensions, layer shapes, and deployable vs. training-only heads must be immediately readable:
- **3 Equal-Height Dashed Columns (`header_style="accent_bar"`)**: Column 1 (~46% width, blue) encodes parallel input branches; Column 2 (~29% width, sage) performs gated/residual fusion and concatenation; Column 3 (~18% width, lavender) hosts output heads. Left-aligned `4×17 px` vertical accent bars anchor the column headers without crowding center-top space.
- **Internal Lane Dividers (Zero Nested Boxes)**: Separate the 3–4 parallel input lanes in Column 1 with subtle `lane_divider()` dashed hairlines. Match each modality to its natural tensor micro-visual: `bar_spectrum()` for 1D sensor profiles, `padded_vector_strip()` for zero-padded condition vectors, `padded_matrix_grid()` for variable-count obstacle tables, and `token_cells()` for low-dimensional ego states; follow each lane with compact rotated `layer_stack()` vertical slabs (tapering height + progressive shade stepping).
- **Proportional Fusion & Dual Heads**: Converge streams through crisp single-outline `op_circle()` nodes (`dot`, `plus`, `C`) into a strictly dimension-proportional `concat_bar()` and shared backbone slab; split to a solid tinted deployable `head_card()` (with `distribution_curve_glyph()` for continuous policies) and a pure-white dashed training-only `head_card(..., dashed=True)`.
- **Full-Width Bottom Legend Strip**: Anchor `legend_bar()` below all three columns to decode both operator glyphs (`⊙`, `+`, `C`) and arrow semantics (primary forward stream, gated residual path, training-only dashed branch) in one tidy row.

## 8. Layered Software / Cyber-Physical System Architecture (`nordic` / `morandi_loop`)
Best for thesis system chapters (Web UI + API/Preflight Gate + Real-Time Simulation/Control Core + Database/Archive Layer):
- **4 Horizontal Dashed Layers (`header_style="accent_bar"`)**: Assign one semantic palette family per architectural tier (e.g., Steel Blue = Presentation/UI, Lavender = Service & Verification Gate, Warm Apricot = Real-Time Scheduling & Physics Core, Sage Green = Storage & Read-Only Archives).
- **Structured Pastel Module Cards + Semantic Icons**: Replace plain floating text strips with aligned bordered pastel cards inside each tier, paired with recognizable vector icons (`monitor_icon()` for 2D/3D display, `shield_icon()` for safety/preflight gates, `cycle_loop_icon()` between coupled real-time loops, and `db_cylinder_icon()` for databases and read-only research archives).
- **Color-Coded Vertical Dataflows + Bottom Legend**: Distinguish control loops, configuration/preflight validation, read-only replay queries, and transactional persistence via clean orthogonal colored/dashed arrows summarized in a bottom `legend_bar()`.
