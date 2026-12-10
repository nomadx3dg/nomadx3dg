# Fonts

GitHub shows the README graphics as images, and images cannot load web fonts. So the generator
embeds subset copies of these fonts (base64 woff2) inside each SVG that uses them.

| Family | Use | Files | License |
| --- | --- | --- | --- |
| Bricolage Grotesque | headings, project names, numbers | `bricolage-grotesque-{500,700,800}.woff2` | SIL OFL 1.1 (`OFL-bricolage-grotesque.txt`) |
| IBM Plex Mono | small technical metadata | `ibm-plex-mono-{400,500}.woff2` | SIL OFL 1.1 (`OFL-ibm-plex-mono.txt`) |
| Satoshi | body text, descriptions, buttons | `satoshi-{400,500}.woff2` (not included) | ITF Free Font License (Fontshare) |

Satoshi is not bundled: its license does not allow redistributing the font files. To enable it,
download Satoshi from https://www.fontshare.com/fonts/satoshi and run, for each weight:

    pip install fonttools brotli
    python scripts/subset_fonts.py satoshi 400 path/to/Satoshi-Regular.woff2
    python scripts/subset_fonts.py satoshi 500 path/to/Satoshi-Medium.woff2
    python -m generator

Until those files exist, text set in Satoshi falls back to the system sans-serif and the build
prints a `[fonts] ... not found` line.
