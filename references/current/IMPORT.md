# Importing a Figma frame into Paper, exactly

How the frames in `README.md` were brought in on 2026-11-13, and how to add another. The goal is a Paper artboard
that is the same picture as the Figma frame, built from live layers. No redesign, no tidying, no improved copy.

## Per frame

1. **Read the frame.** `get_design_context(fileKey, nodeId)` (load the `figma-design-to-code` skill first) returns
   reference code, asset URLs and a screenshot. The screenshot is the target. A large frame returns only metadata —
   read its visible children one by one instead. A sheet over a dimmed screen: read the sheet node, not the frame.
2. **Download every asset** with `curl` into `assets/<frame>/`, named for what it is. Check each file is non-empty.
   A photo or bitmap the code references but does not declare comes from `download_assets` on that node.
3. **Create the artboard** at 393 wide and the frame's own height, `position:relative; overflow:hidden`, named in
   plain words.
4. **Write the HTML** in four to six `write_html` calls, one per major block.
5. **Screenshot and compare** with the Figma render, side by side and by measurement. Fix every difference. Compare
   blocks at scale 2; a full artboard screenshot is JPEG and reads up to 1 px off, and one taller than about 2000 px
   is downscaled.
6. Add the row to `README.md`.

Several frames at once: one builder per Paper page, a shared written brief, and each builder's report checked by a
second pair of eyes against Figma before the frame is called matching. Fifteen frames took four builders about 25
minutes.

## Translating Figma's code to Paper

**Layout.** Inline styles; flexbox, padding and gap. No `margin`, `display:grid`, `display:inline` or tables.
`position:absolute` is fine for overlays, badges and bars. Figma's stacking (`inline-grid` with `ml`/`mt` children)
becomes a `position:relative` box with absolute children. A negative margin (an overlap) becomes a slot shorter by
the overlap that the element overflows. Negative padding folds into the parent's padding.

**Borders.** In Paper a border adds to the box. In Figma it depends on the node, and the code does not say which:
library instances (nav discs, pills, chips, most cards) keep the stroke inside, so take the border width off the
padding or set the size explicitly; hand-built boxes (sheets, dashed bands, some cards) count it in layout, so keep
the padding and add the border. Tell them apart from the metadata — a child at x = 17 in a 16-padded box means the
stroke counts — and always check the box's height against the render. `border-width` must be a literal, never a
`var()`. Paper's `dashed` is much finer than Figma's dashes: export the node's dashed stroke as an SVG overlay.
Absolute children of a bordered box are measured from inside the border, as in CSS.

**Transforms.** Paper keeps only `rotate`, around the element's **top-left** corner: to rotate w × h by θ about its
centre, add `dx = cx − (cx·cosθ − cy·sinθ)`, `dy = cy − (cx·sinθ + cy·cosθ)` to its left/top (`cx = w/2`,
`cy = h/2`). **`scaleX(-1)` and `scaleY(-1)` are silently dropped** — a flipped icon needs a mirrored copy of the SVG
(its content wrapped in `<g transform="matrix(-1 0 0 1 W 0)">`), and flip-plus-rotate needs the transform baked into
the SVG. This was caught on the Home tab icon only by zooming in; check every flipped icon.

**Colour and type.** Use the file's tokens where the value is exactly a token (`var(--color-gray-900)`,
`var(--text-body-lg)`, `var(--leading-body-lg)`, `var(--font-weight-semibold)`); anything else stays the frame's
literal value — never round to the nearest token. Literal hex inside gradients. **Every text node carries
`font-family:var(--font-sans)`**; the status-bar clock is Roboto. Letter-spacing in `em`. Copy is kept character for
character, spelling included.

**Assets.** Place local files as `<img src="paper-asset:///absolute/path">` at the SVG's own root size. Never redraw
an icon or swap in another set. An SVG with `<foreignObject>` (how Figma exports an angular-gradient stroke, such as
a timer ring) renders blank in Paper — rasterise it or rebuild the fill, and say so. SVG blur filters, clip paths,
masks and linear gradients render fine.

**What may be flattened to one image:** a promo banner, a photo, a map tile, an illustration, and the screen behind
a sheet's scrim. Text, buttons, cards, rows, tags, timers' digits, bars and sheets are always live.

## Figma export traps

- A PNG export of a child node is opaque, composited over its ancestors' fills; an SVG export carries the canvas,
  section and frame rectangles ahead of the artwork. For a transparent asset export SVG and strip those shapes.
- Exporting a child taller than its frame returns only the clipped part — convenient for sheet backdrops.
- Exporting a main component by the id in the code can return a blank image; export the instance in the frame.
  Instance-child ids (`I…;…`) are rejected — export the nearest plain-id ancestor.
- `get_screenshot` returns 1× whatever `maxDimension` says; a section render at its native size, cropped, is the way
  to get every frame of a section in one call.
- A scrim's variable can disagree with its render. Sample a dimmed white pixel: `#7f7f7f` is black at 50 %.
- A sheet's backdrop is not necessarily the neighbouring screen; import what is behind this sheet.
- The same status bar differs between frames (clock `#111827` or `#1d1b20`, camera cutout present or empty).
- Layer names go stale — a frame named *Red Card Waived* is the New Job alert, *Past Week* is a red-cards week page.
  Name the artboard for what it shows.
- Each Figma connector stops after roughly 25–45 calls in a short window; one `get_design_context` per frame and
  `download_assets` only when needed kept four builders under it.

## Paper traps

- `write_html` with `mode:"replace"` drops `position` and offsets on the new root and sometimes on its direct
  children; re-apply with `update_styles` and check. **`replace` on an artboard deletes the artboard.**
- The screenshot straight after a write can be blank or stale; take it again.
- A 1.5 px border lays out as about 1 px.
- `get_node_info` and `get_tree_summary` return no sizes for a page that is not on screen; measure from screenshots.
- `<x-paper-clone>` nodes are inserted **before** new markup whatever the HTML order, and a `style` on the clone is
  ignored: fix stacking with `move_nodes` and position with `update_styles`.
- A fractional border (1.5 px, 1.641 px) renders as 1 px: draw it as `box-shadow: inset 0 0 0 <w>` and add the width
  to the padding. Image positions snap to whole pixels — a hairline at x.5 can vanish; shift it inside its SVG.
- Check which status bar the frame uses before setting the clock: the Android bar's clock is Roboto 500 14/20, the
  iOS bar's is SF Pro Text 600 17/22 (available in Paper). A status-bar instance can be scaled, clipping its clock.
- An angular-gradient stroke is reported by the design context as a plain border; the render shows the truth.
