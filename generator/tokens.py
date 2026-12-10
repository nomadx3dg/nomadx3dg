"""Design tokens: every colour, typeface and size used by the generated graphics."""

W = 830          # width of every full-width graphic (GitHub's README column is ~880px)
PAD = 32         # inner padding of panels

C = {
    "bg": "#08080a",       # near-black page
    "panel": "#121215",    # panel fill, a step above the page
    "raised": "#18181c",   # badges, plates
    "line": "#2d2d33",     # borders
    "soft": "#1e1e23",     # hairlines inside panels
    "ink": "#f0edf7",      # soft white
    "muted": "#9996a6",    # secondary text
    "dim": "#656270",      # tertiary text
    "accent": "#dcdae3",   # silver
    "deep": "#6c6a76",     # mid gray for quiet details
    "lav": "#a9a4c2",      # very subtle lavender, used only in the hero
}

# Graphics render inside <img>, where web fonts cannot be linked. Faces found in fonts/ are
# embedded (subset, base64) into every SVG that uses them; the stacks below are only the fallback.
FONTS = {
    "display": "'Bricolage Grotesque',system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
    "sans": "'Satoshi',system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
    "mono": "'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace",
}
FACES = {"Bricolage Grotesque": "bricolage-grotesque", "Satoshi": "satoshi", "IBM Plex Mono": "ibm-plex-mono"}
# Average advance width in em, used to wrap text without a font engine (a little generous).
ADV = {"display": 0.55, "sans": 0.53, "mono": 0.6}

HEAT = ["#1b1b20", "#2b2a31", "#47454f", "#7c7a86", C["accent"]]
