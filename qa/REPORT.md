# Valeria Vinci quality review

Static version 1.001 · 12 styles · 27 December 2026

| Google Fonts profile | PASS | WARN | INFO | SKIP | FAIL | ERROR | FATAL |
|---|---:|---:|---:|---:|---:|---:|---:|
| FontBakery 1.1.0 | 1275 | 58 | 73 | 1239 | 0 | 0 | 0 |
| Fontspector 1.9.3 | 1176 | 98 | 140 | 704 | 0 | 0 | 0 |

Counts represent individual check results. Both runs used --skip-network on the entire static family. Inapplicable and network-dependent checks are recorded as skipped, including checks dependent on downstream metadata. Upstream acceptance and trademark availability are separate matters.

## Results to review

- alt_caron
- contour_count
- googlefonts/glyphsets/shape_languages
- googlefonts/metadata/unreachable_subsetting
- googlefonts/vendor_id
- outline_jaggy_segments
- overlapping_path_segments

MCVI is a project-specific four-character vendor code. It is not asserted to be registered with Microsoft. The subsetting report depends on downstream metadata. Inspect auxiliary characters before promising full language coverage. Decomposed carons require visual review. Compare contour-count recommendations with intentional design details. Inspect any residual outline warnings in the two JSON reports before tagging a release.

## Additional tests

All static TTF files were rebuilt twice in a clean, dependency-pinned environment. SHA-256 values matched. The Latin Core test uses glyphsets 1.1.0. The verification script checks all 319 required mappings, plus a selection of decomposed strings and fourteen nonspacing marks. OpenType Sanitizer accepted TTF and WOFF2 exports. Chromium loaded each local webfont. These checks do not replace proofing on paper, on target devices or in native Windows and macOS applications.
