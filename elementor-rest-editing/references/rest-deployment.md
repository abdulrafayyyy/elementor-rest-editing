# REST and deployment

## Discover and target

- Probe GET /wp-json/ for namespaces; confirm the actual permissions and supported route schema. Use HTTPS and a revocable WordPress application password per application. Do not repurpose a login password. Store credentials outside tracked files and never echo auth headers.
- Use GET /wp-json/wp/v2/pages/{id}?context=edit or the actual registered post type. Elementor stores a serialized tree in meta._elementor_data. Theme Builder templates may expose elementor_library; check whether a template is actually assigned to the location by inspecting conditions and rendered location markers. If REST cannot establish location assignment, create/assign through the supported editor with authorization.
- Native WP post content and Elementor metadata are different storage paths. Inspect the actual renderer before editing.
- New page hierarchy is the top-level parent field, and theme/page template is the top-level template field. A nested slug or meta._wp_page_template may save without taking effect. Check rendered body classes and canonical route.
- CPTs need show_in_rest and appropriate custom-fields support for registered meta. Register precise type and authorization callbacks. Flush rewrite rules only when needed using a supported admin mechanism, never on every page request.
- Always inspect existing native widget examples. For shortcode widgets the field is normally shortcode, not title; links use the widget's supported link/dynamic URL field, not a made-up href field on a container. A saved unknown control may render nothing. Nested-menu panels may be positional children and require the corresponding dropdown flag; verify actual open state and rendered links. Do not deploy unknown widgets to a public page for testing.

## Lossless editing

Save the original full edit-context JSON to private storage, not a repository. Decode the serialized tree with a type-preserving parser (e.g. Python json or JS JSON), preserve nulls, arrays versus objects, numeric types, unknown keys, IDs, globals and all non-target nodes. Windows PowerShell ConvertTo-Json defaults/depth and ANSI decoding can corrupt a document. Use explicit UTF-8 bytes and high enough depth if using PowerShell; prefer lossless structural editing or narrow validated string surgery if round-trip invariants cannot be proven.

- Existing IDs are not necessarily eight hex characters. Preserve them; assign unique valid IDs to newly created widgets using the established site format. Assert no unintended ID loss or duplicates. Avoid cloning global/template IDs blindly.
- Locate by ID AND expected widget type/current value. Fail on ambiguous matches, stale revisions or unexpected structure. Re-running an injector must replace its owned block rather than append duplicates; mark owned CSS/HTML blocks with distinct stable names.
- Validate JSON parsing, document structure, type fidelity, changed paths and expected unaffected properties before write. Then send only intended fields. A 200 is not proof; GET edit context again and structurally compare the target subtree and original protected nodes.
- For existing global kit style IDs, inspect actual globals and the control's real key for each widget. A missing global may fall back silently. Existing global declarations can override local values; prefer an established token or deliberately remove only a conflicting reference in a scoped exception.
- Preserve native form names/IDs, notification actions, routing, dynamic tags, and accessible behavior when changing presentation. Treat backend actions as a separate change.

## Cache and production safety

Elementor may serve parsed element cache, generated CSS, page assets, or a CDN cache after the database is correct. If available and authorized, DELETE /wp-json/elementor/v1/cache after the batch; this can be site-wide, so serialize writes and invalidations. Otherwise use Elementor's supported Regenerate CSS & Data/cache UI and relevant hosting cache controls. Do not create an anonymous GET-triggered cache deleter or flush all caches repeatedly. Check actual public HTML, CSS, cache-busted requests and user-visible normal URL; a changed byte count alone is weak evidence.

For new server-side snippets, syntax-check locally/staging; use minimal supported hooks with correct guards, deploy inactive where supported, check baseline homepage and affected URL; activate and immediately verify both; deactivate/restore if broken. Do not enable unauthenticated write endpoints. Use capability/token checks appropriate to operation, server-side validation and rate limits for public submissions. Do not expose private content in scripts, data attributes, REST public fields or backups.

On accidental conflict or regression, stop concurrent writes, recover only your affected document from the verified snapshot, re-read and check public pages. Do not roll back unrelated approved changes. If an endpoint is unavailable, report concrete capability limits instead of inventing settings.

## Windows details

Use explicit UTF-8 and avoid BOM/ANSI rewrites. Send HTTP JSON with a proper content type and UTF-8 bytes. PowerShell variable names are case-insensitive; avoid header/content name collisions. Use literal paths and safe shell quoting; do not place secrets into scripts, commits or terminal output. For HTTP status failures inspect the response and route capabilities before retrying; do not retry a possibly successful mutation without readback.

For an offline first-pass structural guard: `python scripts/verify_tree.py before.json after.json --allow <expected-node-id> ...`. It detects unexpected node edits, adds/removals, ordering and type drift. Inspect the actual allowed-node field diff separately; it does not authorize changes or test rendering.

## Cache-optimizer and measured frontend pitfalls

A deferral/guest cache layer can rewrite inline scripts, image attributes, and initial HTML. Verify the first guest visit in a fresh browser context, before pointer interaction, and inspect navigation/resource timing; a second document reload can invalidate a single-navigation benchmark. If an essential scoped widget initializer is delayed, use the installed optimizer's supported exclusions for that script only; verify direct startup and repeated visits. Do not disable global caching, tracking, ads, or consent flows just to improve a lab score.

For WebMCP or similar emerging browser APIs, feature-detect and degrade gracefully; verify real native registration and invocation using a supported browser context, not a mock. Keep public read-only tools constrained to public data and validate the schema. Distinguish experimental feature flags from broadly deployed browser support.
