# Valeria Vinci

Valeria Vinci is a typeface by Marco Vinci. A display serif for editorial titles. Tapered terminals and contrasting strokes distinguish the upright and slanted styles. It supports the Google Fonts Latin Core character set, including combining accents and language-specific punctuation.

[Marco Vinci](https://marcovinci.net) · Version 1.001 · SIL Open Font License 1.1

![Valeria Vinci specimen](fonts/valeriavinci/article/specimen.svg)

## Using the family

The [TrueType files](fonts/valeriavinci) install individually. Remove earlier development builds before installing an update. Open [the specimen](Specimen.pdf) for a complete Regular glyph chart and weight comparisons. Download this repository and open web/index.html locally to test the WOFF2 fonts.

The 12 static styles are Black, BlackItalic, Bold, BoldItalic, Italic, Light, LightItalic, Medium, MediumItalic, Regular, SemiBold, SemiBoldItalic.

Each style has 380 glyphs and 371 Unicode mappings. The first stylistic set changes a, g and R. Standard ligatures include fi, fl, ff, ffi and ffl. Discretionary ligatures include Ve, um, mi, ia. Mark positioning supports separate accents above and below letters. See [Glyphs.csv](Glyphs.csv) for the actual inventory.

## Editing the sources

Each master in sources/ is a compressed UFO 3 project. Open the UFOZ directly in a compatible editor or extract its internal .ufo directory. Preserve the feature file and anchors. Repack with the .ufo folder at the archive root when editing externally. The JSON file polish.json selects individual outlines for the final contour pass in build.py.

## Rebuilding

Tested with CPython 3.12 on Linux x86-64. From the repository root, create a fresh virtual environment and run the following commands.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
python verify.py
python web.py
```

The build uses fontmake and the pathops backend, adjusts outlines and metrics, adds STAT information and applies ttfautohint and gftools. Timestamps are fixed. To compare a rebuild with the checked-in binaries, use git diff --exit-code -- fonts. The verification script checks Unicode coverage, shaping, ligatures, marks and OpenType Sanitizer. Binary hashes are in qa/verification.csv.

## Quality review

See [qa/REPORT.md](qa/REPORT.md). To repeat the full local profiles, use a separate environment with FontBakery 1.1.0 and the Fontspector 1.9.3 executable on PATH.

```sh
fontbakery check-googlefonts --skip-network --json qa/fontbakery.json fonts/valeriavinci/*.ttf
fontspector -p googlefonts --skip-network --json qa/fontspector.json fonts/valeriavinci/*.ttf
```

Before submitting upstream, repeat both checks with network access. The descriptive text for the repository is kept at the root. The Google Fonts family folder contains the article and specimen. These files are a submission candidate. Google Fonts has not reviewed or accepted this release.

## License

Copyright 2026 The Valeria Vinci Project Authors (https://marcovinci.net)

The font software is distributed under the [SIL Open Font License 1.1](OFL.txt). Include the license when redistributing the font software.
