---
name: elementor-rest-editing
description: Build, edit, and verify existing WordPress Elementor sites through authorized REST access or the editor. Use for native widgets, templates, global tokens, reusable components, responsive layouts, interaction states, and fixes that save but fail to render.
---

# Elementor REST editing

Preserve the existing brand, content, destinations, and native editor workflow. Work within the requested scope; do not change a theme, plugin, global kit, or unrelated templates just to fix one page.

## Workflow

1. Discover the actual REST namespaces, post type, active kit, template assignment, widget IDs and existing rendered components. Use the site's authorized credentials via environment variables; do not log credentials. Read the current edit-context metadata and public page.
2. Capture a real desktop and mobile baseline; measure the bug (DOM, computed styles, bounding rectangles, actual interaction). Consult Google Chrome's [Modern Web Guidance](https://developer.chrome.com/docs/modern-web-guidance/get-started) for the specific responsive, semantic, motion or contrast problem when available.
3. Reuse native widgets, the existing token system and functioning controls. Clone proven native settings and choose the smallest appropriate variant. Avoid one-off styling, unnecessary animation, duplicate microcopy and mockups that don't communicate the work. Keep markup and event semantics accessible.
4. Back up the full original document privately. Modify only owned/targeted nodes, validate structural invariants, save once, read back independently, and compare the changed fields and untouched nodes. Serialize production mutations; never race site-wide cache invalidations. Follow [REST and deployment](references/rest-deployment.md).
5. Verify the public page after cache invalidation on the desktop and phone widths actually affected. Test click/keyboard/touch, focus, loading, disabled, success and reduced-motion states where relevant; inspect the actual visual frame, not just HTTP or computed declarations. Follow [UI and interactions](references/ui-interactions.md) and [Media and forms](references/media-and-forms.md).
6. Report only observed outcomes, what is pending, and any limitations. If live content regresses, restore the exact affected snapshot and recheck. Do not claim visual approval based on structural tests.

## Reference routing

- REST schema, readback, cache, templates, CPTs, native widget keys, safe production changes: [REST and deployment](references/rest-deployment.md).
- Design tokens, layout, component variants, CSS specificity, hover/press/focus, menu safety, mobile sliders: [UI and interactions](references/ui-interactions.md).
- Lazy-load media, exact mockup geometry, video loops, form reliability and true gating: [Media and forms](references/media-and-forms.md).

Official references: [Elementor data structure](https://developers.elementor.com/docs/data-structure/), [global styles](https://developers.elementor.com/docs/data-structure/global-styles/), [WordPress REST authentication](https://developer.wordpress.org/rest-api/using-the-rest-api/authentication/). Runtime/version-specific behaviors are observations, not promises; probe the installed site.
