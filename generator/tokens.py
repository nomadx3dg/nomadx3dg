"""Design tokens: every colour, typeface and size used by the generated graphics."""

W = 830          # width of every full-width graphic (GitHub's README column is ~880px)
PAD = 32         # inner padding of panels

C = {
    "bg": "#09090c",       # near-black page
    "panel": "#121218",    # panel fill, a step above the page
    "raised": "#18181f",   # badges, plates
    "line": "#2e2d38",     # borders
    "soft": "#1e1d27",     # hairlines inside panels
    "ink": "#f0edf7",      # soft white
    "muted": "#9996a6",    # secondary text
    "dim": "#656270",      # tertiary text
    "accent": "#a99aff",   # Replicka violet, used sparingly
    "deep": "#5a4fb0",     # deeper violet for quiet details
}

# Graphics render inside <img>, so only system fonts are available.
FONTS = {
    "serif": "Georgia,'Iowan Old Style','Palatino Linotype','Noto Serif','DejaVu Serif',serif",
    "sans": "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
    "mono": "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace",
}
# Average advance width in em, used to wrap and centre text without a font engine.
ADV = {"serif": 0.52, "sans": 0.54, "mono": 0.61}

HEAT = ["#1b1a22", "#2d2a4a", "#473f83", "#7a6bd6", C["accent"]]
