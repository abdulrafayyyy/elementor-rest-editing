# UI and interaction QA

## System and design quality

Use the actual active kit (global typography, colors, spacing and radius) and native reusable components, not a visually similar collection of inline styles. Resolve real global IDs and each widget's control key from an existing instance. Measure rendered type size, weight, letter spacing and line-height at representative widths; do not copy only clamp() maxima. Use a clear hierarchy, balanced headings (text-wrap: balance as progressive enhancement), deliberate section gaps and minimal necessary copy. Keep approved hero, carousel, related-work and brand marks untouched when editing a case-study body. Different project palette treatments are content-specific, not a system reset.

Use scoped tokens for consistent row gaps, container max width, image aspect ratio and breakpoint. Native Elementor gaps/padding and content_width may differ from default assumptions. Inspect actual DOM: saved container classes may not render; use the actual element ID/class with a narrow scope rather than relying on invented selectors. Do not set blanket heading gradients or remove all filters without proving which layer causes the artifact. Use grid minmax(0,1fr) and intrinsic sizing to prevent width drift. Responsive visual order may alternate on desktop but maintain logical DOM/focus order on mobile.

## Components and states

An established button component needs variants: full CTA, compact icon, menu item, segmented control, form submit/loading. Do not force the CTA's rolling label onto every small control or menu. Keep actions, hrefs, accessible names, brand icons, solid/outline variants per design system, and registered callbacks. A reused button should be a real shared component/configuration, not duplicated CSS.

- Reserve both label widths and icon slot. Center the text+icon group together. Different labels may need an intrinsic max-width grid slot; don't guess by character count.
- Animate icon/text/fill as a coordinated unit within fixed geometry. Clip the rolling track, not the whole focus outline. If both transitions should roll in the same direction, build both explicitly; on rapid re-entry cancel/reconcile current animation. Add a restrained press response without delaying navigation. Respect prefers-reduced-motion.
- Verify foreground **and** fill contrast against the actual surface; on transparent/outlines compare against the background below, not just the button's idle color. Keep text readable (WCAG AA 4.5:1 normal text, 3:1 large; relevant non-text indicators 3:1). The hover outline must not dissolve against the section. Ensure focus and loading/disabled contrast; never globally reset every button to inherit colors or globally force fill on all SVG paths (brand logos can break).
- Computed pseudo-element white does not mean visible white: inspect clip-path, opacity, layering and screenshots at idle, mid-transition and settled state. Verify keyboard focus-visible, pointerleave, tap/press and rapid re-entry. Use browser CDP matched CSS rules or DevTools to identify the specific conflicting declaration before changing it. Preserve visible focus indicators.
- Shared directional menu highlight: one positioned layer tracks actual row geometry, smoothly moving either direction, with contrast during interpolation; keyboard focus moves the same indicator. Do not apply independent fill-sweep animations to menu rows. Close on Escape, outside pointer and ordinary activation; retain copy/share functionality.

## Navigation and responsive

Desktop mega menu: trigger label and chevron share one hit target/state and align with other nav labels in all states. Anchor to actual header bounds, prevent viewport clipping; manage stacking context and pointer-events so hero layers do not intercept it. Hover intent must allow transfer into panel; support keyboard and touch activation independently of pointer hover. Preview changes should use actual matching assets, brief copy, consistent frame ratios and dynamic accessible state. Keep preview loading early enough to show on first open. Do not introduce collisions or move CTAs when panel opens; compare bounding boxes before/after.

Carousels: never make first swipe depend on entrance script initialization. Use native fallback horizontal scroll/snap when appropriate; restore selected position when enhancement starts. Test a real pointer/touch gesture before JS initializes, not merely calling next(). Mobile must preserve visual identity without forcing desktop hover or heavy pointer loops. Keep default native cursor unless a custom cursor is requested, and remove leftover cursor:none/dots only within intended scope. On drag use meaningful native grab states.

## Browser checklist

At 320/390, tablet breakpoint, 1024/1440 and wide desktop if applicable: check no unexpected horizontal overflow, all visible content loads, input/scroll/keyboard order remains logical, header/menus/buttons do not shift, reduced motion uses a static equivalent, focus rings visible. Check actual load-more results and loading contrast, not just an onclick. Capture representative screenshots after scrolling and rendering, inspect them. Record scope, actual observed dimensions, tested routes and remaining limitations. A pixel-perfect screenshot at one width is not evidence of working interactions or other breakpoints.

## Stable startup and motion performance

When native widgets or custom metadata mount after paint, reserve the actual settled dimensions (including header/footer strips) in CSS before initialization. Measure layout-shift sources and compare before/after screenshots at the actual breakpoint, pointer capabilities and height; do not assume a fixed reserve works across different carousel geometries. A hidden fallback divider that vanishes on enhancement can itself cause a shift. Scope CSS to the same capability branch and preserve focus, drag/swipe and reduced-motion behavior.

Use existing handcrafted motion references as design input, not a mandate to add animation. Prefer compositor transforms/opacity and CSS scroll/view timelines for genuine scroll containers when supported; feature-detect both timeline and range, keep content visible without enhancement, respect reduced motion, and retain native fallback or existing interaction logic. Avoid replacing gesture-driven transformed carousels with an incompatible CSS scroll timeline.
